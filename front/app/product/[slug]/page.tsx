import Image from "next/image";
import { notFound } from "next/navigation";
import AddToCart from "@/components/product/AddToCart";
import ColorSwitcher from "@/components/product/ColorSwitcher";
import {
  getSiblingProducts,
} from "@/data/products";
import { formatPrice } from "@/lib/format";
import { useProduct } from "@/hooks/useProduct";
import { Product } from "@/types/index";
import { getProduct } from "@/api/products.api";
import { getProducts } from "@/api/products.api";
import axios from "axios";

type Props = {
  params: Promise<{ slug: string }>;
};

export default async function ProductPage({ params }: Props) {
  const { slug } = await params;
  let product: Product;
  try {
    product = await getProduct(slug);
  } catch (e) {
    if (axios.isAxiosError(e) && e.response?.status === 404) notFound();
    throw e; // autre erreur : Next affichera la page d'erreur
  }
  const all = await getProducts();
  const siblings = all.filter((p) =>  p.id !== product.id);
  return (
    <div className="mx-auto grid w-full max-w-7xl grid-cols-1 gap-6 px-6 py-5 md:grid-cols-3 md:gap-8 md:py-10">
      <div className="relative aspect-square overflow-hidden rounded-md bg-sand md:col-span-2">
        <Image
          src={`/products/${product.slug}.jpg`}
          alt={product.name}
          fill
          priority
          sizes="(min-width: 768px) 60vw, 100vw"
          className="object-cover"
        />
      </div>

      <div className="space-y-6 md:col-span-1">
        <div className="space-y-2">
          <h1 className="text-4xl">{product.name}</h1>
          <p className="text-lg text-ink-soft">{formatPrice(product.price)}</p>
        </div>
        <ColorSwitcher
          current={product}
          siblings={siblings}
        />
        <AddToCart productId={product.id} productName={product.name} />
        <p className="text-sm leading-relaxed">{product.description}</p>
      </div>
    </div>
  );
}
