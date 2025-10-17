function ItemsPage(){
    return (
    <>
      <div className="dark:bg-gray-900 bg-white h-screen">
        <div className="w-screen h-1/10 dark:bg-gray-800 py-5 mb-5">
          <p className="dark:text-white text-gray-800 text-center text-4xl">ToDo List SPA(Single page application)</p>
        </div>

        <div>
          <p className="dark:text-white text-gray-800 text-4xl px-6 font-sans">Lista nome-lista</p>
        </div>
        <hr className="w-lg h-1 mx-auto my-4 bg-gray-100 border-0 rounded-sm md:my-10 dark:bg-gray-700"/>
      </div>
    </>
  )
}

export default ItemsPage