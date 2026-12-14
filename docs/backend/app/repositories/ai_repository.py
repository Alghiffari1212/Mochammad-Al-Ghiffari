from typing import List, Optional
from sqlalchemy.orm import Session
from app.models.db_models import DatasetLatih, SystemLog


class AIRepository:
    """Lapisan akses data korpus dataset_latih dan log performa inferensi AI."""

    def __init__(self, db: Session):
        self.db = db

    def get_all_datasets(self) -> List[DatasetLatih]:
        return self.db.query(DatasetLatih).order_by(DatasetLatih.id.asc()).all()

    def get_by_kode(self, kode_dokumen: str) -> Optional[DatasetLatih]:
        return self.db.query(DatasetLatih).filter(DatasetLatih.kode_dokumen == kode_dokumen).first()

    def create_dataset(self, item: DatasetLatih) -> DatasetLatih:
        self.db.add(item)
        self.db.commit()
        self.db.refresh(item)
        return item

    def log_inference(self, latency_ms: int, status_code: str) -> SystemLog:
        log_entry = SystemLog(
            module_name="AI_CLASSIFIER",
            action_name="KNN_COSINE_PREDICT",
            latency_ms=latency_ms,
            status_code=status_code,
        )
        self.db.add(log_entry)
        self.db.commit()
        self.db.refresh(log_entry)
        return log_entry
