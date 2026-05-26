from flask import Blueprint, jsonify, request

from data.series_data import series
from models.serie_model import Serie

series_bp = Blueprint("series", __name__)


@series_bp.route("/series", methods=["GET"])
def listar_series():
    """
    Lista todas as séries
    ---
    tags:
      - Séries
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
    tags:
      - Séries
    responses:
      200:
        description: Séries bem avaliadas
    """

    top = [s for s in series if s["nota"] > 8]

    return jsonify(top)

@series_bp.route("/series", methods=["POST"])
def adicionar_serie():
    """
    Adiciona uma nova série
    ---
    tags:
      - Séries

    parameters:
      - in: body
        name: body
        required: true
        schema:
          type: object
          properties:
            nome:
              type: string
              example: Stranger Things
            genero:
              type: string
              example: Ficção Científica
            nota:
              type: number
              example: 9.2
    responses:
      201:
        description: Série adicionada com sucesso
      400:
        description: Erro de validação
    """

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