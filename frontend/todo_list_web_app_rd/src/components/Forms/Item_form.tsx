import { useForm } from "react-hook-form";
import { itemStates, type Item, type ItemCreate } from "../../utils/objects"
import { ModalContext } from "../Modal"
import { use } from "react";
import MySelect from "../MySelect";
import Action_button from "../Action_button";
import { apiRequest } from "../../utils/api";

type Props = 
    | {list_id: number; update?: false; defaultValue?: Item; triggerRefresh: () => void}
    | {list_id: number; update: true; defaultValue: Item; triggerRefresh: () => void}


function Item_form({list_id, update, defaultValue, triggerRefresh}: Props){
    const closeModal = use(ModalContext)
    const options = itemStates.map(s => ({label: s, value: s}))
    
    const { register, handleSubmit, formState: { errors }, setValue, watch } = useForm<ItemCreate>({
        defaultValues: {
            text: defaultValue ? defaultValue.text : "",
        }
    });

    let select_defaultValue
    if (defaultValue)
        select_defaultValue = {label: defaultValue?.state, value: defaultValue?.state}

    const onSubmit = (data: ItemCreate) => {
        console.log(data);
        if(!update){
            apiRequest("/items", {...data, list_id: list_id}, undefined, "POST")
        }

        closeModal()
        setTimeout(() => {
            triggerRefresh()
        }, 1000);
    }

    return (
        <>
        <form className="w-[30vw] mx-auto" onSubmit={handleSubmit(onSubmit)}>
            <div className="mb-5">
                <label htmlFor="text" className="block mb-2 text-sm font-medium text-gray-900 dark:text-white">Testo</label>
                <input 
                    type="text" 
                    id="text" 
                    className="bg-gray-50 border border-gray-300 text-gray-900 text-sm rounded-lg focus:ring-blue-500 focus:border-blue-500 block w-full p-2.5 dark:bg-gray-700 dark:border-gray-600 dark:placeholder-gray-400 dark:text-white dark:focus:ring-blue-500 dark:focus:border-blue-500" 
                    placeholder="Nome lista" 
                    {...register("text", { required: "Il nome è obbligatorio" })}
                />
                {errors.text && <span className="text-red-500 text-sm">{errors.text.message}</span>}
            </div>
            <div className="mb-5">
                <label htmlFor="state" className="block mb-2 text-sm font-medium text-gray-900 dark:text-white">Stato</label>
                <MySelect 
                    id="state"
                    options={options}
                    onChange={(selectedOption) => setValue("state", selectedOption?.value || "")}
                    defaultValue={defaultValue ? select_defaultValue : options[0]}
                />
                {errors.state && <span className="text-red-500 text-sm">{errors.state.message}</span>}
            </div>
            <Action_button classes="p-2 text-lg">{update ? "Modifica": "Crea"}</Action_button>
        </form>
        </>
    )
}

export default Item_form