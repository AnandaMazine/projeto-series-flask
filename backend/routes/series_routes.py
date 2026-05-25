from flask import Blueprint, jsonify, request

from data.series_data import series
from models.serie_model import Serie

series_bp = Blueprint("series", __name__)


@series_bp.route("/series", methods=["GET"])
def listar_series():
    """
    Lista todas as séries
    ---
    responses:
      200:
        description: Lista de séries
    """

    return jsonify(series)


@series_bp.route("/series/top", methods=["GET"])
def top_series():
    """
    Lista séries com nota acima de 8
    ---
    responses:
      200:
        description: Séries bem avaliadas
    """

    top = [s for s in series if s["nota"] > 8]

    return jsonify(top)


@series_bp.route("/series", methods=["POST"])
def adicionar_serie():

    dados = request.json

    try:

        nova_serie = Serie(**dados)

        serie = {
            "id": len(series) + 1,
            **nova_serie.dict()
        }

        series.append(serie)

        return jsonify({
            "mensagem": "Série adicionada com sucesso!"
        }), 201

    except Exception as e:

        return jsonify({
            "erro": str(e)
        }), 400