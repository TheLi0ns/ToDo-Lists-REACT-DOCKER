export const API_URL = "http://localhost:8080"

export function apiRequest(path: string, body?: object, searchParams?: object, method: "GET" | "POST" | "PUT" | "DELETE" = "GET"){
    const url = `${API_URL}${path}${searchParams ? `?${new URLSearchParams(searchParams as Record<string, string>)}`: "" }`
    
    const req = body ? {method: method, body: JSON.stringify(body), headers: {'Content-Type': 'application/json'}} : {method: method}

    fetch(url, req)
        .catch(alert)
}