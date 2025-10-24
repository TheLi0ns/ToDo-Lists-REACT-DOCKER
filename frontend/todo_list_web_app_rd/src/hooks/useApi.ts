import { useEffect, useState } from "react";

const API_URL = "http://localhost:8080"

function useApi<T>(path: string, body?: object, searchParams?: object, method: "GET" | "POST" | "PUT" | "DELETE" = "GET"): 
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
    
    const req = body ? {method: method, body: JSON.stringify(body)} : {method: method}

    useEffect(() => {
        fetch(url, req)
            .then(res => res.json())
            .then(setData)
            .catch(setError)
            .finally(() => setLoading(false))
    }, [url])

    return {data, isLoading, error}
}

export default useApi