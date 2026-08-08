from rest_framework import permissions

ROLE_RANK = {'viewer': 0, 'editor': 1, 'owner': 2}

class HasBoardRole(permissions.BasePermission):
    """
    Checks the requesting user's role on the board a given object belongs to.
    Read-only methods require 'viewer', write methods require 'editor'+.
    """
    def get_board(self, obj):
        # Board, Column, Card all resolve to a board differently
        if hasattr(obj, 'boardmembership_set'):  # it's a Board
            return obj
        if hasattr(obj, 'board'):  # it's a Column
            return obj.board
        if hasattr(obj, 'column'):  # it's a Card
            return obj.column.board

    def has_object_permission(self, request, view, obj):
        board = self.get_board(obj)
        membership = board.boardmembership_set.filter(user=request.user).first()
        if not membership:
            return False
        required = 'viewer' if request.method in permissions.SAFE_METHODS else 'editor'
        return ROLE_RANK[membership.role] >= ROLE_RANK[required]