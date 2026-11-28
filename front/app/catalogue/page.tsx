import ProductList from '@/components/product/ProductList'
import { products } from '@/data/products'
import { useProducts } from '@/hooks/useProducts';

const page = () => {
  return (
    <div className='max-w-7xl mx-auto w-full px-6 py-5 sm:py-10 space-y-10'>
        <h1 className='text-4xl'>Produits</h1>
        <ProductList />
    </div>
  )
}

export default page
