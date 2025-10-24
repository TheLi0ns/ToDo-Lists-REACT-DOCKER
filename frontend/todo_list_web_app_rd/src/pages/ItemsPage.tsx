import { useNavigate, useSearchParams } from "react-router-dom"
import Item from "../components/Objects/Item"
import { colorsClasses } from "../utils/colors"
import Button_modal from "../components/Button_modal"
import Return_button from "../components/Return_button"
import Item_form from "../components/Forms/Item_form"
import useApi from "../hooks/useApi"
import { type Item as TItem, type List as TList} from "../utils/objects"
import Loading_spinner from "../components/Loading_spinner"
import { useState } from "react"

function ItemsPage(){
    const navigate = useNavigate();

    const [params] = useSearchParams()
    const list_id = Number(params.get("id"))

    const {data: list, isLoading: isLoading_list, error: error_list} = useApi<TList>(`/lists/${list_id}`)
    
    const [refreshTrigger, setRefresh] = useState(0)
    const triggerRefresh = () => setTimeout(() => setRefresh(refreshTrigger+1), 1000)
    
    const {data: items, isLoading: isLoading_items, error: error_items} = useApi<TItem[]>("/items", undefined, {list_id: list_id}, "GET", refreshTrigger)

    const handle_return = () =>{
        navigate("/")
    }

    return (
    <>
        <Return_button navigateTo={handle_return}/>
        <div className="flex flex-row">
            <Loading_spinner isLoading={isLoading_list}>
                { () => {
                    if (list)
                        return (
                            <p className="dark:text-white text-gray-800 text-4xl px-6 font-sans basis-3/4">Lista: {list.name}</p>
                        ) 
                }}
            </Loading_spinner>
            <Button_modal text="Crea nuovo elemento" classes="ml-auto mr-3 justify-end">
                <Item_form list_id={list_id} triggerRefresh={triggerRefresh}/>
            </Button_modal>
        </div>
        <hr className="w-lg h-1 mx-auto my-4 bg-gray-200 border-0 rounded-sm md:my-10 dark:bg-gray-700"/>
        <Loading_spinner isLoading={isLoading_list}>
            { () => {
                if (list)
                    return (
                        <div className={`w-screen h-fit ${colorsClasses[list!.color].full} py-5 mb-5`}>
                            <div className="flex flex-col p-5">
                                <Loading_spinner isLoading={isLoading_items}>
                                    {() => items!.map((i) => (
                                        <Item key={i.id} item={i} refreshTrigger={triggerRefresh}/>
                                    ))} 
                                </Loading_spinner>
                            </div>
                        </div>
                    )
            }}
        </Loading_spinner>
    </>
  )
}

export default ItemsPage