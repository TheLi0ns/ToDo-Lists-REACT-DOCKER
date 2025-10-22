import todos from "../todos.json"
import List from "../components/Objects/List"
import Button_modal from "../components/Button_modal";
import List_form from "../components/Forms/List_form";

function ListsPage(){
  return (
    <>
      <div className="flex flex-row">
        <p className="dark:text-white text-gray-800 text-4xl px-6 font-sans basis-3/4">Benvenuto Utente</p>
        <Button_modal text="Crea nuova lista" classes="ml-auto mr-3 justify-end">
          <List_form />
        </Button_modal>
      </div>
      <hr className="w-lg h-1 mx-auto my-4 bg-gray-200 border-0 rounded-sm md:my-10 dark:bg-gray-700"/>
      <div className="w-screen h-fit dark:bg-gray-800 bg-gray-200 py-5 mb-5">
        <div className="grid lg:grid-cols-8 md:grid-cols-4 sm:grid-cols-3 grid-cols-2 gap-5 p-5"> 
          {todos.map((l) => {
            const {items, ...l_i} = l;
            return (
              <List key={l.id} list={l_i}/>
          )})} 
        </div>
      </div>
    </>
  )
}

export default ListsPage