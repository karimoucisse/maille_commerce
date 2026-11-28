// src/api/cart.ts
import { api } from "@/lib/api";
import type { Cart } from "@/types";

export const fetchCart = () => api.get<Cart>("/cart").then((r) => r.data);
export const addToCart = (product_id: number, quantity = 1) =>
  api.post<Cart>("/cart/items", { product_id, quantity }).then((r) => r.data);
export const updateCartItem = (id: number, quantity: number) =>
  api.patch<Cart>(`/cart/items/${id}`, { quantity }).then((r) => r.data);
export const removeCartItem = (id: number) =>
  api.delete<Cart>(`/cart/items/${id}`).then((r) => r.data);
