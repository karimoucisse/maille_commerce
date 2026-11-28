export type Product = {
  id: string;
  slug: string;
  name: string;
  color: string;
  price: number;
  size: string;
  stock: number;
  description: string;
  created_at: string;
};

export type CartLine = {
  productId: string;
  quantity: number;
};

export type CartItem = Product & { quantity: number };
