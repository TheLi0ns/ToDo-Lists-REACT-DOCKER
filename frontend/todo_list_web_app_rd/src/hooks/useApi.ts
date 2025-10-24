import { useEffect, useState } from "react";
import { API_URL } from "../utils/api";

function useApi<T>(path: string, body?: object, searchParams?: object, method: "GET" | "POST" | "PUT" | "DELETE" = "GET", requestAgain?: number): 
    {
        data: T | null;
        isLoading: boolean;
        error: string | null;
    }
{
    const [data, setData] = useState(null)
    const [isLoading, setLoading] = useState(true)
    const [error, setError] = useState(null)

    const url = `${API_URL}${path}${searchParams ? `?${new URLSearchParams(searchParams as Record<string, string>)}`: "" }`
    
    const req = body ? {method: method, body: JSON.stringify(body), headers: {'Content-Type': 'application/json'}} : {method: method}

    useEffect(() => {
        setLoading(true)
        fetch(url, req)
            .then(res => res.json())
            .then(setData)
            .catch(setError)
            .catch(alert)
            .finally(() => setLoading(false))
    }, [url, requestAgain])

    return {data, isLoading, error}
}

export default useApi