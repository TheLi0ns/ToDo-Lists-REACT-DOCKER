import type { ItemProp } from "../../utils/objects";

function Item({item}: ItemProp){

    return (
        <>
            <div className="card shadow-lg w-full rounded-sm p-3 dark:bg-gray-900/30 bg-gray-200/30 mb-3">
                <div className="flex flex-row">
                    <div className="basis-3/4 inline-flex items-center">
                        <p className="dark:text-white">{item.text}</p>
                    </div>
                    <div className="basis-3/16 inline-flex items-center">
                        <p className="dark:text-white">{item.state}</p>
                    </div>
                    <div className="basis-1/16">
                        <button className="inline-flex h-10 w-10 items-center justify-center rounded-full bg-red-500 dark:bg-red-700 text-white drop-shadow-sm transition-colors duration-150 hover:bg-red-600 hover:dark:bg-red-800">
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