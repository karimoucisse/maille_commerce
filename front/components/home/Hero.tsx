import Image from "next/image";
import { HERO_IMAGE_SLUG } from "@/lib/constants";
import Link from "next/link";

const Hero = () => {
  return (
    <section className="gap-4 grid grid-rows-1 md:grid-cols-3  min-h-100 md:min-h-110">
      <div className="flex md:items-end pb-8">
        <h1 className="text-4xl font-bold md:text-5xl lg:text-7xl">
          élégance tricotée
        </h1>
      </div>
      <div className="md:col-span-2 row-start-1 md:col-start-2 w-full relative bg-red-400 md:px-20">
        <Link
          href={`/product/${HERO_IMAGE_SLUG}`}
          className="absolute inset-0 z-10"
        >
          <Image
            src={`/products/${HERO_IMAGE_SLUG}.jpg`}
            alt={HERO_IMAGE_SLUG}
            fill
            priority
            quality={100}
            sizes="(min-width: 768px) 60vw, 100vw"
            className="object-cover"
          />
        </Link>
      </div>
    </section>
  );
};

export default Hero;
