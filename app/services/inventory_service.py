from app.models.spare_part import SparePart
from app.database import db

class InventoryService:
    @staticmethod
    def add_spare_part(data):
        part = SparePart(
            name=data['name'],
            category=data['category'],
            price=data['price'],
            quantity=data['quantity'],
            supplier_id=data['supplier_id']
        )
        db.session.add(part)
        db.session.commit()
        return part

    @staticmethod
    def get_all_parts(low_stock_threshold=None):
        query = SparePart.query
        if low_stock_threshold is not None:
            query = query.filter(SparePart.quantity < low_stock_threshold)
        return query.all()

    @staticmethod
    def get_part_by_id(part_id):
        return SparePart.query.get(part_id)

    @staticmethod
    def update_part(part_id, data):
        part = SparePart.query.get(part_id)
        if not part:
            return None
        
        if 'name' in data:
            part.name = data['name']
        if 'category' in data:
            part.category = data['category']
        if 'price' in data:
            part.price = data['price']
        if 'quantity' in data:
            part.quantity = data['quantity']
        
        db.session.commit()
        return part

    @staticmethod
    def delete_part(part_id):
        part = SparePart.query.get(part_id)
        if part:
            db.session.delete(part)
            db.session.commit()
            return True
        return False
