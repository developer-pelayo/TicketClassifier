def classify_category(text):
    if any(word in text for word in [
        "cobro", "pago", "tarjeta", "factura", "suscripción", "reembolso", "devol"
    ]):
        return "billing"
    elif any(word in text for word in [
        "contraseña", "iniciar sesión", "login", "acceso", "cuenta", "bloquead", "restablecer"
    ]):
        return "account_access"
    elif any(word in text for word in [
        "error", "lenta", "blanco", "fallo", "no carga", "se cierra", "subir archivos", "adjuntar"
    ]):
        return "technical_issue"
    elif any(word in text for word in [
        "sugerencia", "me gustaría", "estaría genial", "sería útil", "integración", "modo oscuro", "mejora", "exportar"
    ]):
        return "feature_request"
    else:
        return "other"


def classify_urgency(text, category):
    if category == "account_access":
        if any(word in text for word in [
            "no puedo", "bloquead", "contraseña", "acceso", "entrar", "restablecer"
        ]):
            return "high"
        else:
            return "medium"

    elif category == "billing":
        if any(word in text for word in [
            "cobro", "cobrado", "reembolso", "tarjeta", "método de pago", "pago"
        ]):
            return "high"
        elif "factura" in text:
            return "medium"
        else:
            return "medium"

    elif category == "technical_issue":
        if any(word in text for word in [
            "se cierra", "no carga", "pantalla en blanco"
        ]):
            return "high"
        else:
            return "medium"

    elif category == "feature_request":
        return "low"

    else:
        if any(word in text for word in ["urgente", "cuanto antes"]):
            return "high"
        elif any(word in text for word in ["cambio de datos", "actualizar"]):
            return "low"
        else:
            return "medium"


def assign_team(category):
    if category == "billing":
        return "billing"
    elif category == "technical_issue":
        return "tech"
    elif category == "feature_request":
        return "product"
    else:
        return "support"
    

def predict_ticket(subject, message):
    text = (subject + ". " + message).lower()

    category = classify_category(text)
    urgency = classify_urgency(text, category)
    team = assign_team(category)

    return {
        "category": category,
        "urgency": urgency,
        "team": team
    }


