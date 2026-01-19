from app.models.supplier import Supplier
from app.database import db

class SupplierService:
    @staticmethod
    def create_supplier(data):
        supplier = Supplier(
            name=data['name'],
            contact_info=data.get('contact_info'),
            address=data.get('address')
        )
        db.session.add(supplier)
        db.session.commit()
        return supplier

    @staticmethod
    def get_all_suppliers():
        return Supplier.query.all()

    @staticmethod
    def get_supplier_by_id(supplier_id):
        return Supplier.query.get(supplier_id)

    @staticmethod
    def update_supplier(supplier_id, data):
        supplier = Supplier.query.get(supplier_id)
        if not supplier:
            return None
        
        if 'name' in data:
            supplier.name = data['name']
        if 'contact_info' in data:
            supplier.contact_info = data['contact_info']
        if 'address' in data:
            supplier.address = data['address']
        
        db.session.commit()
        return supplier
