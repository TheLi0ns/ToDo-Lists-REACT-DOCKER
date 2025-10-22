import { colorsClasses } from "../../utils/colors";

function Color_singleValue({...props}){
    let data = colorsClasses[props.getValue()[0].value]
    return (
        <div className="flex flex-row p-2 w-full bg-gray-100 dark:bg-gray-700 dark:text-white">
            <p className="basis-6/8">{data.label}</p>
            <div className="basis-1/8 inline-flex gap-3 justify-end">
                <div className={`border-gray-200 border-4 h-full aspect-square ${data.light}`}></div>
                <div className={`border-gray-800 border-4 h-full aspect-square ${data.dark}`}></div>
            </div>
        </div>
    );
}

export default Color_singleValue