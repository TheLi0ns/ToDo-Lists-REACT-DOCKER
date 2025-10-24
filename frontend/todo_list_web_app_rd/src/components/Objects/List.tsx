import { useNavigate } from "react-router-dom"
import { colorsClasses } from "../../utils/colors"
import { getPin, type List as TList} from "../../utils/objects";
import { useModal } from "../../hooks/useModal";
import Modal from "../Modal";
import List_form from "../Forms/List_form";
import { useState } from "react";
import { apiRequest } from "../../utils/api";

function List({list, refreshTrigger}: {list: TList, refreshTrigger:()=>void, key: number}){    
    const navigate = useNavigate();

    const [isHoverEnabled, setIsHoverEnabled] = useState(true);

    const {isOpen: isModalOpen, open: openModal, close: closeModal} = useModal()
    
    const rotations: string[] = ["-rotate-1", "rotate-1", "rotate-0", "rotate-2", "-rotate-2"]
    const rotation: string = rotations[list.id % rotations.length]
    
    const pin_poss: string[] = ["left-[48%]", "left-[52%]", "left-1/2", "left-[46%]", "left-[54%]"]
    const pin_pos: string = pin_poss[list.id % pin_poss.length]

    const handleClick = () => {
        navigate(`/list?id=${list.id}`);
    }

    const handleDelete = () => {
        apiRequest(`/lists/${list.id}`, undefined, undefined, "DELETE")
        refreshTrigger()
    }

    return (
        <div className={`card shadow-lg w-full aspect-square ${colorsClasses[list.color].full} rounded-sm p-3 transition ${rotation} transform-gpu group 
            ${isHoverEnabled ? "hover:z-10 hover:scale-120 hover:shadow-5xl hover:rotate-0" : ""} `} onClick={handleClick}>
            <div className={`absolute -top-1 ${pin_pos} -translate-x-1/2 text-2xl transition-all duration-300`}>
                {getPin(list.pinShape, list.pinColor)}
            </div>
            <div className={`absolute top-1 right-1 text-2xl transition-all duration-300`}>
                <button className="inline-flex h-10 w-10 items-center justify-center rounded-full dark:bg-white/20 bg-gray-600/30 transition-colors duration-150 dark:hover:bg-white/10 hover:bg-gray-600/40 text-white dark:text-black"
                    onClick={(e) => {e.stopPropagation(); setIsHoverEnabled(false); handleDelete()}}>
                    <svg className="h-6 w-6 fill-current" viewBox="0 0 16 16">
                        <path d="M5.5 5.5A.5.5 0 0 1 6 6v6a.5.5 0 0 1-1 0V6a.5.5 0 0 1 .5-.5m2.5 0a.5.5 0 0 1 .5.5v6a.5.5 0 0 1-1 0V6a.5.5 0 0 1 .5-.5m3 .5a.5.5 0 0 0-1 0v6a.5.5 0 0 0 1 0z"/>
                        <path d="M14.5 3a1 1 0 0 1-1 1H13v9a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V4h-.5a1 1 0 0 1-1-1V2a1 1 0 0 1 1-1H6a1 1 0 0 1 1-1h2a1 1 0 0 1 1 1h3.5a1 1 0 0 1 1 1zM4.118 4 4 4.059V13a1 1 0 0 0 1 1h6a1 1 0 0 0 1-1V4.059L11.882 4zM2.5 3h11V2h-11z"/>
                    </svg>
                </button>
            </div>
            <div className={`absolute top-1 left-1 text-2xl transition-all duration-300`}>
                <button className="inline-flex h-10 w-10 items-center justify-center rounded-full dark:bg-white/20 bg-gray-600/30 transition-colors duration-150 dark:hover:bg-white/10 hover:bg-gray-600/40 text-white dark:text-black" 
                    onClick={(e) => {e.stopPropagation(); setIsHoverEnabled(false); openModal()}}>
                    <svg width="20" height="20" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
                        <path d="M16.5 3.5L20.5 7.5L9 19H5V15L16.5 3.5Z" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
                        <path d="M15 5L19 9" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
                    </svg>
                </button>
                <Modal isOpen={isModalOpen} onClose={() => {closeModal(); setIsHoverEnabled(true)}}>
                    <List_form update defaultValue={list} triggerRefresh={refreshTrigger}/> 
                </Modal>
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