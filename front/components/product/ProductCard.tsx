// Product.tsx
import Image from "next/image";
import { Product } from "@/types/index";
import Link from "next/link";

type Props = {
  product: Product;
  priority?: boolean;
};
// react-toastify
const ProductCard = ({ product, priority = false }: Props) => {
  return (
    <Link href={`/product/${product.slug}`} className="w-full ">
      <div className="flex w-full flex-col gap-2">
        <div className="relative aspect-square w-full overflow-hidden rounded-md cursor-pointer">
          <Image
            src={`/products/${product.slug}.jpg`}
            alt={product.name}
            fill
            priority={priority}
            quality={100}
            sizes="(min-width: 1024px) 25vw, (min-width: 768px) 33vw, (min-width: 640px) 50vw, 100vw"
            className="object-cover transition-transform duration-500 hover:scale-[1.03]"
          />
        </div>
        <div>
          <h2 className="text-lg sm:text-xl font-semibold">{product.name}</h2>
          <p className="text-sm text-zinc-500">€{product.price}</p>
        </div>
      </div>
    </Link>
  );
};

export default ProductCard;
