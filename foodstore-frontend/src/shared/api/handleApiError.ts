import axios from "axios";

export function handleApiError(error: unknown): string {
    if (axios.isAxiosError(error)) {
        const detalle = error.response?.data?.detail;

        if (typeof detalle === "string") {
            return detalle;
        }

        if (Array.isArray(detalle)) {
            return detalle
                .map((item) => item.msg)
                .join(", ");
        }

        return "Ocurrió un error inesperado. Intentá nuevamente.";
    }

    if (error instanceof Error) {
        return error.message;
    }

    return "Ocurrió un error inesperado. Intentá nuevamente.";
}