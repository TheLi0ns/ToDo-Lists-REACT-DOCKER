import List from "../components/Objects/List"
import Button_modal from "../components/Button_modal";
import List_form from "../components/Forms/List_form";
import useApi from "../hooks/useApi";
import { type List as TList } from "../utils/objects";
import Loading_spinner from "../components/Loading_spinner";
import { useState } from "react";

function ListsPage(){

  const [refreshTrigger, setRefresh] = useState(0)
  const triggerRefresh = () => setTimeout(() => setRefresh(refreshTrigger+1), 1000)

  let {data: lists, isLoading, error} = useApi<TList[]>("/lists", undefined, undefined, 'GET', refreshTrigger)

  return (
    <>
      <div className="flex flex-row">
        <p className="dark:text-white text-gray-800 text-4xl px-6 font-sans basis-3/4">Benvenuto Utente</p>
        <Button_modal text="Crea nuova lista" classes="ml-auto mr-3 justify-end">
          <List_form triggerRefresh={triggerRefresh}/>
        </Button_modal>
      </div>
      <hr className="w-lg h-1 mx-auto my-4 bg-gray-200 border-0 rounded-sm md:my-10 dark:bg-gray-700"/>
      <div className="w-screen h-fit dark:bg-gray-800 bg-gray-200 py-5 mb-5">
        <div className="grid lg:grid-cols-8 md:grid-cols-4 sm:grid-cols-3 grid-cols-2 gap-5 p-5">
          <Loading_spinner isLoading={isLoading}>
            {() => lists!.map((l) => (
              <List key={l.id} list={l} refreshTrigger={triggerRefresh}/>
            ))} 
          </Loading_spinner> 
        </div>
      </div>
    </>
  )
}

export default ListsPage