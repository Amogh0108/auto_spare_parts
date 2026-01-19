from app.models.transaction import Transaction
from app.models.spare_part import SparePart
from app.database import db

class TransactionService:
    @staticmethod
    def process_transaction(data):
        # Atomic transaction logic
        try:
            part = SparePart.query.with_for_update().get(data['spare_part_id'])
            if not part:
                return None, "Spare part not found"
            
            quantity_sold = data['quantity']
            if part.quantity < quantity_sold:
                return None, "Insufficient stock"
            
            # Reduce inventory
            part.quantity -= quantity_sold
            
            # Create transaction record
            total_cost = part.price * quantity_sold
            transaction = Transaction(
                spare_part_id=part.id,
                quantity=quantity_sold,
                total_cost=total_cost
            )
            
            db.session.add(transaction)
            db.session.commit()
            return transaction, None
            
        except Exception as e:
            db.session.rollback()
            return None, str(e)

    @staticmethod
    def get_all_transactions():
        return Transaction.query.all()
