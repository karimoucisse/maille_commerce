// src/hooks/useProduct.ts
"use client";
import { useEffect, useState } from "react";
import axios from "axios";
import { getProduct } from "@/api/products.api";
import { getErrorMessage } from "@/lib/api";
import type { Product } from "@/types";

export function useProduct(slug: string) {
  const [product, setProduct] = useState<Product | null>(null);
  const [loading, setLoading] = useState(true);
  const [notFound, setNotFound] = useState(false);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    const controller = new AbortController();
    setLoading(true);
    setNotFound(false);
    setError(null);

    getProduct(slug, controller.signal)
      .then(setProduct)
      .catch((e) => {
        if (e.code === "ERR_CANCELED") return;
        if (axios.isAxiosError(e) && e.response?.status === 404) setNotFound(true);
        else setError(getErrorMessage(e));
      })
      .finally(() => setLoading(false));

    return () => controller.abort();
  }, [slug]);

  return { product, loading, notFound, error };
}
