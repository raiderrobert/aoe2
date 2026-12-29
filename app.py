from starlette.applications import Starlette
from starlette.config import Config
from starlette.routing import Route
from starlette_graphene3 import GraphQLApp, make_graphiql_handler

from core import graphql

config = Config(".env")
graphql_app = GraphQLApp(schema=graphql.schema, on_get=make_graphiql_handler())
app = Starlette(debug=True, routes=[Route("/", graphql_app)])
