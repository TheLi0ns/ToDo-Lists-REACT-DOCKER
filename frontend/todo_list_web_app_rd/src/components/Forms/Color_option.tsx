import { colorsClasses } from "../../utils/colors";

function Color_option({data, value, children, label, ...props}){
    return (
        <div  ref={props.innerRef} {...props.innerProps} className="flex flex-row p-2  bg-gray-100 hover:bg-gray-300 dark:bg-gray-700 dark:hover:bg-gray-600 dark:text-white">
            <p className="basis-3/4">{label}</p>
            <div className="basis-1/4 inline-flex gap-3 justify-end">
                <div className={`border-gray-200 border-4 h-full aspect-square ${colorsClasses[value].light}`}></div>
                <div className={`border-gray-800 border-4 h-full aspect-square ${colorsClasses[value].dark}`}></div>
            </div>
        </div>
    );
}

export default Color_option