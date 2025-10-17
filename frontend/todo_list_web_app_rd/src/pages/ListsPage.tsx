import todos from "../todos.json"
import List from "../components/List"

function ListsPage(){
    return (
    <>
      <div className="dark:bg-gray-900 bg-white h-screen">
        <div className="w-screen h-1/10 dark:bg-gray-800 bg-gray-200 py-5 mb-5">
          <p className="dark:text-white text-gray-800 text-center text-4xl">ToDo List SPA(Single page application)</p>
        </div>

        <div>
          <p className="dark:text-white text-gray-800 text-4xl px-6 font-sans">Benvenuto Utente</p>
        </div>
        <hr className="w-lg h-1 mx-auto my-4 bg-gray-200 border-0 rounded-sm md:my-10 dark:bg-gray-700"/>
        <div className="w-screen h-fit dark:bg-gray-800 bg-gray-200 py-5 mb-5">
          <div className="grid lg:grid-cols-8 md:grid-cols-4 sm:grid-cols-3 grid-cols-2 gap-5 p-5"> 
            {todos.map((l) => (
                <List key={l.id} list={l}/>
            ))} 
          </div>
        </div>
      </div>
    </>
  )
}

export default ListsPage