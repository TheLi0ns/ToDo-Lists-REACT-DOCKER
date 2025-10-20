import Select from "react-select";
import Color_option from "./Color_option";
import { colorsClasses } from "../utils/colors";
import Color_singleValue from "./Color_singleValue";
import Action_button from "./Action_button";
import { use, useState } from "react";
import { useForm } from "react-hook-form";
import { ModalContext } from "./Modal";
import type { ListCreate } from "../utils/objects";

function List_form(){
    const closeModal = use(ModalContext)   
    const options = Object.values(colorsClasses).map(color => ({label: color.label, value: color.value}))

    // Aggiunta di React Hook Form
    const { register, handleSubmit, formState: { errors }, setValue, watch } = useForm<ListCreate>({
        defaultValues: {
            name: "",
            color: options[0]?.value || "",
            pinColor: "",
            pinShape: ""
        }
    });

    let [pinColor, setPinColor] = useState("")
    let [pinShape, setPinShape] = useState("")

    const lowOpacity = (color: string, shape: string) => {
        return (pinColor != "" && pinColor != color) || (pinShape != "" && pinShape != shape)
    }

    // Funzione di submit
    const onSubmit = (data: ListCreate) => {
        console.log(data);
        // Qui puoi gestire l'invio del form

        closeModal()
    }

    return (
        <form className="w-[30vw] mx-auto" onSubmit={handleSubmit(onSubmit)}>
            <div className="mb-5">
                <label htmlFor="name" className="block mb-2 text-sm font-medium text-gray-900 dark:text-white">Nome</label>
                <input 
                    type="text" 
                    id="name" 
                    className="bg-gray-50 border border-gray-300 text-gray-900 text-sm rounded-lg focus:ring-blue-500 focus:border-blue-500 block w-full p-2.5 dark:bg-gray-700 dark:border-gray-600 dark:placeholder-gray-400 dark:text-white dark:focus:ring-blue-500 dark:focus:border-blue-500" 
                    placeholder="Nome lista" 
                    {...register("name", { required: "Il nome è obbligatorio" })}
                />
                {errors.name && <span className="text-red-500 text-sm">{errors.name.message}</span>}
            </div>
            <div className="mb-5">
                <label htmlFor="color" className="block mb-2 text-sm font-medium text-gray-900 dark:text-white">Color</label>
                <Select 
                    id="color" 
                    options={options}
                    classNames={{
                        container: () => 'relative bg-gray-300 dark:bg-gray-700',
                        control: () => 
                            `border-gray-300 dark:bg-gray-700 
                            focus:border-blue-500 focus:dark:border-blue-900
                            rounded-lg bg-gray-100 dark:bg-gray-700 transition-colors`,
                        input: () => 'text-gray-900',
                        menu: () => 'mt-1 border border-gray-900 rounded-lg shadow-lg bg-white z-10',
                        menuList: () => 'py-1 dark:bg-gray-700 bg-gray-200',
                        indicatorsContainer: () => 'absolute right-0 h-full bg-gray-100 dark:bg-gray-700',
                        dropdownIndicator: () => 'hover:bg-gray-100 dark:hover:bg-gray-600 p-1 text-gray-600 dark:text-gray-300',
                    }}
                    components={{
                        Option: (props) => <Color_option {...props} />,
                        ValueContainer: (props) => <Color_singleValue {...props} />
                    }}
                    isClearable={false}
                    isSearchable={false}
                    defaultValue={options[0]}
                    onChange={(selectedOption) => setValue("color", selectedOption?.value || "")}
                />
                {errors.color && <span className="text-red-500 text-sm">{errors.color.message}</span>}
            </div>
            <div className="mb-5">
                <label htmlFor="name" className="block mb-2 text-sm font-medium text-gray-900 dark:text-white">Magnete</label>
                <div className="flex flex-col w-[70%]">
                    <div className="flex flex-row items-center">
                        <div className="basis-1/4"></div>
                        <div className="basis-1/4 flex justify-center">
                            <input 
                                type="radio" 
                                name="pinColor" 
                                id="orange" 
                                value="orange" 
                                {...register("pinColor", { required: "Seleziona un colore per il magnete" })}
                                onChange={(e) => {
                                    setPinColor(e.target.value);
                                    setValue("pinColor", e.target.value);
                                }}
                            />
                        </div>
                        <div className="basis-1/4 flex justify-center">
                            <input 
                                type="radio" 
                                name="pinColor" 
                                id="yellow" 
                                value="yellow" 
                                {...register("pinColor", { required: "Seleziona un colore per il magnete" })}
                                onChange={(e) => {
                                    setPinColor(e.target.value);
                                    setValue("pinColor", e.target.value);
                                }}
                            />
                        </div>
                        <div className="basis-1/4 flex justify-center">
                            <input 
                                type="radio" 
                                name="pinColor" 
                                id="green" 
                                value="green" 
                                {...register("pinColor", { required: "Seleziona un colore per il magnete" })}
                                onChange={(e) => {
                                    setPinColor(e.target.value);
                                    setValue("pinColor", e.target.value);
                                }}
                            />
                        </div>
                    </div>

                    <div className="flex flex-row items-center">
                        <input 
                            type="radio" 
                            name="pinShape" 
                            id="square" 
                            value="square" 
                            className="basis-1/4" 
                            {...register("pinShape", { required: "Seleziona una forma per il magnete" })}
                            onChange={(e) => {
                                setPinShape(e.target.value);
                                setValue("pinShape", e.target.value);
                            }}
                        />
                        <div className={`flex items-center justify-center basis-1/4 ${lowOpacity("orange", "square") ? "opacity-50" : ""}`}>🟧</div>
                        <div className={`flex items-center justify-center basis-1/4 ${lowOpacity("yellow", "square") ? "opacity-50" : ""}`}>🟨</div>
                        <div className={`flex items-center justify-center basis-1/4 ${lowOpacity("green", "square") ? "opacity-50" : ""}`}>🟩</div>
                    </div>

                    <div className="flex flex-row items-center">
                        <input 
                            type="radio" 
                            name="pinShape" 
                            id="circle" 
                            value="circle" 
                            className="basis-1/4" 
                            {...register("pinShape", { required: "Seleziona una forma per il magnete" })}
                            onChange={(e) => {
                                setPinShape(e.target.value);
                                setValue("pinShape", e.target.value);
                            }}
                        />
                        <div className={`flex items-center justify-center basis-1/4 ${lowOpacity("orange", "circle") ? "opacity-50" : ""}`}>🟠</div>
                        <div className={`flex items-center justify-center basis-1/4 ${lowOpacity("yellow", "circle") ? "opacity-50" : ""}`}>🟡</div>
                        <div className={`flex items-center justify-center basis-1/4 ${lowOpacity("green", "circle") ? "opacity-50" : ""}`}>🟢</div>
                    </div>
                </div>
                {errors.pinColor && <span className="text-red-500 text-sm">{errors.pinColor.message}</span>}
                {errors.pinShape && <span className="text-red-500 text-sm">{errors.pinShape.message}</span>}
            </div>
            <Action_button type="submit" classes="p-2 text-lg">Crea</Action_button>
        </form>
    );
}

export default List_form