export type Product = {
  id: number; slug: string; name: string; description: string | null;
  color: string; size: string | null; price: number; stock: number; created_at: string;
};
export type CartItem = { id: number; quantity: number; product: Product; line_total_cents: number };
export type Cart = { id: number; items: CartItem[]; total_cents: number };
export type User = { id: number; email: string; full_name: string | null; is_admin: boolean };

export type CartLine = {
  productId: number;
  quantity: number;
};
