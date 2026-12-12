from django.db.models.deletion import ProtectedError
from rest_framework import status
from rest_framework.exceptions import APIException
from rest_framework.views import exception_handler


class ExclusaoProtegida(APIException):
    status_code = status.HTTP_409_CONFLICT
    default_detail = "Não é possível excluir este registro porque há registros vinculados."
    default_code = "exclusao_protegida"


def tratar_excecao_api(exc, context):
    if isinstance(exc, ProtectedError):
        mensagem = getattr(context.get("view"), "mensagem_exclusao_protegida", None)
        exc = ExclusaoProtegida(detail=mensagem)

    return exception_handler(exc, context)
