import type { ReactNode } from "react"

function Loading_spinner({isLoading, children}: {isLoading: boolean, children: (() => ReactNode) | ReactNode}){
    return(
        <>
        {isLoading && (
            <div className="flex justify-center items-center p-4">
                <div className="animate-spin rounded-full h-8 w-8 border-b-2 border-blue-500"></div>
            </div> )
        }
        {!isLoading && (typeof children === "function" ? children() : children)}
        </>
        
    )
}

export default Loading_spinner