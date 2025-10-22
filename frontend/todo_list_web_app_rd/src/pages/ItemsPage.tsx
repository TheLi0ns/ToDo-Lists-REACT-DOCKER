import { useNavigate, useSearchParams } from "react-router-dom"
import Item from "../components/Objects/Item"
import todos from "../todos.json"
import { colorsClasses } from "../utils/colors"
import Button_modal from "../components/Button_modal"
import Return_button from "../components/Return_button"
import Item_form from "../components/Forms/Item_form"

function ItemsPage(){
    const navigate = useNavigate();

    const [params] = useSearchParams()
    const list_id = Number(params.get("id"))
    const list = todos.find((l) => l.id == list_id)!;
    const items = list.items;

    const handle_return = () =>{
        navigate("/")
    }

    return (
    <>
        <Return_button navigateTo={handle_return}/>
        <div className="flex flex-row">
            <p className="dark:text-white text-gray-800 text-4xl px-6 font-sans basis-3/4">Lista: {list.name}</p>
            <Button_modal text="Crea nuovo elemento" classes="ml-auto mr-3 justify-end">
                <Item_form />
            </Button_modal>
        </div>
        <hr className="w-lg h-1 mx-auto my-4 bg-gray-200 border-0 rounded-sm md:my-10 dark:bg-gray-700"/>
        <div className={`w-screen h-fit ${colorsClasses[list!.color].full} py-5 mb-5`}>
            <div className="flex flex-col p-5"> 
            {items.map((i) => (
                <Item key={i.id} item={i}/>
            ))} 
            </div>
        </div>
    </>
  )
}

export default ItemsPage