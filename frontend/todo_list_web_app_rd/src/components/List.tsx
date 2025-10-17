import { useNavigate } from "react-router-dom"
import { colorsClasses } from "../utils/colors"

function List({list}){    
    const navigate = useNavigate();
    
    const rotations: string[] = ["-rotate-1", "rotate-1", "rotate-0", "rotate-2", "-rotate-2"]
    const rotation: string = rotations[list.id % rotations.length]
    
    const pin_poss: string[] = ["left-[48%]", "left-[52%]", "left-1/2", "left-[46%]", "left-[54%]"]
    const pin_pos: string = pin_poss[list.id % pin_poss.length]

    const handleClick = () => {
        navigate(`/list?id=${list.id}`, {state: {list}});
    }

    return (
        <div className={`card shadow-lg w-full aspect-square ${colorsClasses[list.color]} rounded-sm p-3 hover:z-10 hover:scale-120 transition hover:shadow-5xl ${rotation} hover:rotate-0 transform-gpu group`} onClick={handleClick}>
            <div className={`absolute -top-1 ${pin_pos} -translate-x-1/2 text-2xl transition-all duration-300`}>
                🟡
            </div>
            <div className="flex items-center p-7 h-full">
                <p className="dark:text-white line-clamp-3 text-ellipsis overflow-hidden break-words transition-all duration-300 ease-in-out group-hover:line-clamp-none group-hover:overflow-visible group-hover:max-h-none">
                    {list.name}
                </p>
            </div>
        </div>
    )
}

export default List