from django.shortcuts import render
from rest_framework import viewsets, permissions

from boards.permissions import HasBoardRole
from .models import Board, BoardMembership, Column, Card
from .serializers import BoardSerializer, ColumnSerializer, CardSerializer

class BoardViewSet(viewsets.ModelViewSet):
    serializer_class = BoardSerializer
    permission_classes = [permissions.IsAuthenticated, HasBoardRole]

    def get_queryset(self):
        # only boards the requesting user is a member of
        return Board.objects.filter(boardmembership__user=self.request.user)

    def perform_create(self, serializer):
        board = serializer.save(owner=self.request.user)
        BoardMembership.objects.create(board=board, user=self.request.user, role='owner')


class ColumnViewSet(viewsets.ModelViewSet):
    serializer_class = ColumnSerializer
    permission_classes = [permissions.IsAuthenticated, HasBoardRole]

    def get_queryset(self):
        return Column.objects.filter(board__boardmembership__user=self.request.user)


class CardViewSet(viewsets.ModelViewSet):
    serializer_class = CardSerializer
    permission_classes = [permissions.IsAuthenticated, HasBoardRole]

    def get_queryset(self):
        return Card.objects.filter(column__board__boardmembership__user=self.request.user)

# Create your views here.
