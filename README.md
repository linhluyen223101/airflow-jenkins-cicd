# Airflow CI/CD Pipeline With Jenkins + GitHub

## 🔄 CI/CD Flow

```text
Developer
   ↓
(git push main)
GitHub Repository
   ↓
(webhook trigger)
Jenkins Server
   ↓
CI/CD Pipeline
   ├─ Checkout code from GitHub
   ├─ Validate Python DAG (syntax + import)
   └─ Deploy DAG to Airflow Server
   ↓
(SSH + SCP)
Airflow DAGs Folder (/root/airflow/dags)
   ↓
Airflow Scheduler
   ↓
Airflow UI (http://<VM_IP>:8080)
```

---

## 📌 Giải thích

* **Developer → GitHub**
  Push code DAG lên nhánh `main`

* **GitHub → Jenkins (Webhook)**
  * Public Jenkins IP bằng Ngrok
  * Tự động trigger pipeline khi có code mới

* **Jenkins Pipeline**
  * Pull code từ GitHub
  * Kiểm tra DAG (syntax, import)
  * Nếu pass → deploy sang Airflow

* **Deploy (SSH + SCP)**
  Copy file DAG vào thư mục:

  ```
  /root/airflow/dags
  ```

* **Airflow Scheduler**
  Tự động scan DAG mới

* **Airflow UI**
  DAG xuất hiện và có thể trigger chạy

---

## 🎯 Kết quả

* Tự động hóa deploy DAG từ GitHub → Airflow
* Giảm lỗi do code sai trước khi chạy
* Đảm bảo DAG luôn sẵn sàng trên UI
