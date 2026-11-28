// src/api/products.ts
import { api } from "@/lib/api";
import type { Product } from "@/types";

export const getProducts = (params?: { color?: string; in_stock?: boolean }, signal?: AbortSignal) =>
  api.get<Product[]>("/products", { params, signal }).then((r) => r.data);

export const getProduct = (slug: string, signal?: AbortSignal) =>
  api.get<Product>(`/products/${slug}`, { signal }).then((r) => r.data);
