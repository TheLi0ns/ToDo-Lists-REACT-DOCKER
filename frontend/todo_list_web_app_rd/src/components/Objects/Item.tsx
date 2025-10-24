import { useModal } from "../../hooks/useModal";
import { apiRequest } from "../../utils/api";
import type { Item as TItem } from "../../utils/objects";
import Item_form from "../Forms/Item_form";
import Modal from "../Modal";

function Item({item, refreshTrigger}: {item: TItem, refreshTrigger: ()=>void, key: number}){

    const {isOpen: isModalOpen, open: openModal, close: closeModal} = useModal()

    const handleDelete = () => {
        apiRequest(`/items/${item.id}`, undefined, undefined, "DELETE")
        refreshTrigger()
    }

    return (
        <>
            <div className="card shadow-lg w-full rounded-sm p-3 dark:bg-gray-900/30 bg-gray-200/30 mb-3">
                <div className="flex flex-row">
                    <div className="basis-3/4 inline-flex items-center">
                        <p className="dark:text-white">{item.text}</p>
                    </div>
                    <div className="basis-2/16 inline-flex items-center">
                        <p className="dark:text-white">{item.state}</p>
                    </div>
                    <div className="basis-1/16">
                        <button className="inline-flex h-10 w-10 items-center justify-center rounded-full bg-blue-500 dark:bg-blue-700 text-white drop-shadow-sm transition-colors duration-150 hover:bg-blue-600 hover:dark:bg-blue-800" onClick={openModal}>
                            <svg width="20" height="20" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
                                <path d="M16.5 3.5L20.5 7.5L9 19H5V15L16.5 3.5Z" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
                                <path d="M15 5L19 9" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
                            </svg>
                        </button>
                        <Modal isOpen={isModalOpen} onClose={closeModal}>
                            <Item_form update defaultValue={item} triggerRefresh={refreshTrigger} list_id={item.list_id}/>
                        </Modal>
                    </div>
                    <div className="basis-1/16">
                        <button className="inline-flex h-10 w-10 items-center justify-center rounded-full bg-red-500 dark:bg-red-700 text-white drop-shadow-sm transition-colors duration-150 hover:bg-red-600 hover:dark:bg-red-800" onClick={handleDelete}>
                            <svg className="h-6 w-6 fill-current" viewBox="0 0 16 16">
                                <path d="M5.5 5.5A.5.5 0 0 1 6 6v6a.5.5 0 0 1-1 0V6a.5.5 0 0 1 .5-.5m2.5 0a.5.5 0 0 1 .5.5v6a.5.5 0 0 1-1 0V6a.5.5 0 0 1 .5-.5m3 .5a.5.5 0 0 0-1 0v6a.5.5 0 0 0 1 0z"/>
                                <path d="M14.5 3a1 1 0 0 1-1 1H13v9a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V4h-.5a1 1 0 0 1-1-1V2a1 1 0 0 1 1-1H6a1 1 0 0 1 1-1h2a1 1 0 0 1 1 1h3.5a1 1 0 0 1 1 1zM4.118 4 4 4.059V13a1 1 0 0 0 1 1h6a1 1 0 0 0 1-1V4.059L11.882 4zM2.5 3h11V2h-11z"/>
                            </svg>
                        </button>
                    </div>
                </div>
            </div>
        </>
    );
}

export default Item