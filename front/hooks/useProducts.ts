// src/hooks/useProducts.ts
"use client";
import { useEffect, useState } from "react";
import { getProducts } from "@/api/products.api";
import { getErrorMessage } from "@/lib/api";
import type { Product } from "@/types";

export function useProducts(filters?: { color?: string; in_stock?: boolean }) {
  const [products, setProducts] = useState<Product[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const key = JSON.stringify(filters ?? {});

  useEffect(() => {
    const controller = new AbortController();
    setLoading(true);
    getProducts(filters, controller.signal)
      .then((data) => { setProducts(data); setError(null); })
      .catch((e) => { if (e.code !== "ERR_CANCELED") setError(getErrorMessage(e)); })
      .finally(() => setLoading(false));
    return () => controller.abort();
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [key]);



  return { products, loading, error };
}
