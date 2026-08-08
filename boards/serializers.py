from rest_framework import serializers

from .models import Board, BoardMembership, Column, Card


class BoardSerializer(serializers.ModelSerializer):
    class Meta:
        model = Board
        fields = ["id", "name", "owner", "created_at"]
        read_only_fields = ["owner", "created_at"]


class BoardMembershipSerializer(serializers.ModelSerializer):
    class Meta:
        model = BoardMembership
        fields = ["id", "board", "user", "role"]


class ColumnSerializer(serializers.ModelSerializer):
    class Meta:
        model = Column
        fields = ["id", "board", "name", "order"]


class CardSerializer(serializers.ModelSerializer):
    class Meta:
        model = Card
        fields = ["id", "column", "title", "description", "order", "version", "updated_at"]
