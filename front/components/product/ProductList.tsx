
"use client";

import ProductCard from "./ProductCard";
import { useProducts } from "@/hooks/useProducts";


const ProductList = ({  limit = 0 }: {  limit?: number }) => {
  const { products } = useProducts();

  if (!products || products.length === 0) {
    return <p>Aucun produit disponible.</p>;
  }
  if(limit == 0) {
    limit = products.length;
  }

  return (
    <div className="grid grid-cols-2 gap-6 md:grid-cols-4 lg:grid-cols-4">
      {products.slice(0, limit).map((product, index) => (
        <ProductCard key={product.id} product={product} priority={index < 4} />
      ))}
    </div>
  );
};

export default ProductList;
