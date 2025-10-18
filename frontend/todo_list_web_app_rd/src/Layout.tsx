import { Outlet } from "react-router-dom";

function Layout(){
    return(
        <>
            <div className="dark:bg-gray-900 bg-white h-screen">
                <div className="w-screen h-1/10 dark:bg-gray-800 bg-gray-200 py-5 mb-5 flex justify-between items-center">
                    <div className="flex items-center ml-4">
                        <div id="return-button-root"></div>
                    </div>
                    <p className="dark:text-white text-gray-800 text-center text-4xl absolute left-1/2 transform -translate-x-1/2">
                    ToDo List SPA(Single page application)
                    </p>
                    <div className="w-20"></div>
                </div>
                <Outlet />
                <div id="modal-root"></div>
            </div>

            <footer className="dark:bg-gray-800 bg-gray-200 dark:text-white py-4 fixed bottom-0">
                <div className="container mx-auto px-4 text-center">
                    <p className="text-sm">
                    &copy; {new Date().getFullYear()} My App. Tutti i diritti riservati.
                    </p>
                </div>
            </footer>
        </>
    );
}

export default Layout