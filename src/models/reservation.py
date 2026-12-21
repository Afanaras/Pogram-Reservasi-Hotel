"""
Model Entitas: Reservasi & Transaksi
Menyimpan riwayat booking, status inap tamu, dan transaksi pembayaran.
Disimpan pada Linked List sebagai riwayat kronologis.
"""

class Transaction:
    STATUS_LUNAS = "Lunas"
    STATUS_PENDING = "Menunggu Pembayaran"

    def __init__(self, transaction_id: str, reservation_id: str, amount: float, payment_status: str = STATUS_LUNAS):
        self.transaction_id = transaction_id 
        self.reservation_id = reservation_id  
        self.amount = float(amount)             # Nominal pembayaran
        self.payment_status = payment_status    # Lunas / Menunggu Pembayaran

    def __str__(self) -> str:
        return f"[{self.transaction_id}] RSV: {self.reservation_id} | Total: Rp {self.amount:,.0f} | Status: {self.payment_status}"


class Reservation:
    STATUS_BOOKING = "Booking"
    STATUS_CHECKED_IN = "Check-in"
    STATUS_CHECKED_OUT = "Selesai (Check-out)"
    STATUS_CANCELLED = "Dibatalkan"

    def __init__(
        self,
        reservation_id: str,
        guest_id: str,
        room_id: int,
        check_in_date: str,
        check_out_date: str,
        status: str = STATUS_BOOKING,
        transaction: Transaction = None
    ):
        self.reservation_id = reservation_id 
        self.guest_id = guest_id         
        self.room_id = int(room_id)  
        self.check_in_date = check_in_date     
        self.check_out_date = check_out_date 
        self.status = status                    # Booking / Check-in / Selesai / Dibatalkan
        self.transaction = transaction          # Objek Transaction terkait

    def __str__(self) -> str:
        tx_info = f" | Bayar: {self.transaction.payment_status}" if self.transaction else ""
        return (
            f"[{self.reservation_id}] Tamu: {self.guest_id} | Kamar: {self.room_id} | "
            f"Tgl: {self.check_in_date} s/d {self.check_out_date} | Status: {self.status}{tx_info}"
        )

    def to_dict(self) -> dict:
        return {
            "reservation_id": self.reservation_id,
            "guest_id": self.guest_id,
            "room_id": self.room_id,
            "check_in_date": self.check_in_date,
            "check_out_date": self.check_out_date,
            "status": self.status,
            "transaction": {
                "transaction_id": self.transaction.transaction_id,
                "amount": self.transaction.amount,
                "payment_status": self.transaction.payment_status
            } if self.transaction else None
        }
