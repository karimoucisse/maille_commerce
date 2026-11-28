// src/lib/api.ts
// Client axios unique pour toute l'app : à importer partout à la place de "axios".
import axios, { AxiosError } from "axios";

const TOKEN_KEY = "access_token";

// --- Stockage du token (localStorage, uniquement côté navigateur) ---
export const tokenStorage = {
	get: (): string | null =>
		typeof window === "undefined" ? null : localStorage.getItem(TOKEN_KEY),
	set: (token: string) => localStorage.setItem(TOKEN_KEY, token),
	clear: () => localStorage.removeItem(TOKEN_KEY),
};

// --- Instance axios ---
export const api = axios.create({
	baseURL: process.env.NEXT_PUBLIC_API_URL ?? "http://localhost:8000/api/v1",
	timeout: 10_000,
	headers: { "Content-Type": "application/json" },
});

// Avant chaque requête : ajoute le token s'il existe
api.interceptors.request.use((config) => {
	const token = tokenStorage.get();
	if (token) config.headers.Authorization = `Bearer ${token}`;
	return config;
});

// Après chaque réponse : si le token est expiré/invalide (401), on déconnecte
api.interceptors.response.use(
	(response) => response,
	(error: AxiosError) => {
		const isLoginCall = error.config?.url?.includes("/auth/login");
		if (error.response?.status === 401 && !isLoginCall && typeof window !== "undefined") {
			tokenStorage.clear();
			if (window.location.pathname !== "/login") window.location.href = "/login";
		}
		return Promise.reject(error);
	},
);

// --- Auth ---
type TokenResponse = { access_token: string; token_type: string };

// Le login du backend est un formulaire OAuth2 : "username" = l'email, encodé en form-urlencoded
export async function login(email: string, password: string): Promise<TokenResponse> {
	const body = new URLSearchParams({ username: email, password });
	const { data } = await api.post<TokenResponse>("/auth/login", body, {
		headers: { "Content-Type": "application/x-www-form-urlencoded" },
	});
	tokenStorage.set(data.access_token);
	return data;
}

export function logout() {
	tokenStorage.clear();
}

// --- Messages d'erreur lisibles ---
// Le backend renvoie { detail: "texte" } (erreurs métier) ou { detail: [{ msg, ... }] } (validation 422)
export function getErrorMessage(error: unknown): string {
	if (axios.isAxiosError(error)) {
		if (!error.response) return "Serveur injoignable";
		const detail = error.response.data?.detail;
		if (typeof detail === "string") return detail;
		if (Array.isArray(detail)) return detail.map((d: { msg: string }) => d.msg).join(", ");
	}
	return "Une erreur est survenue";
}
