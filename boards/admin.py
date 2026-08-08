from django.contrib import admin
from .models import Board, BoardMembership, Column, Card


@admin.register(Board)
class BoardAdmin(admin.ModelAdmin):
    pass


@admin.register(BoardMembership)
class BoardMembershipAdmin(admin.ModelAdmin):
    pass


@admin.register(Column)
class ColumnAdmin(admin.ModelAdmin):
    pass


@admin.register(Card)
class CardAdmin(admin.ModelAdmin):
    readonly_fields = ("version",)
