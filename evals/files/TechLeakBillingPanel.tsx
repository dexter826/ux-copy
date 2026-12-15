import React from "react";

// TODO: move retry/backoff logic into useBillingSync hook before removing this panel
type TechLeakBillingPanelProps = {
  error?: string;
  count: number;
  onRetry: () => void;
  onExport: () => void;
};

export function TechLeakBillingPanel({ error, count, onRetry, onExport }: TechLeakBillingPanelProps) {
  const rawPayload = JSON.stringify({ status: "error", code: "ERR_BILLING_500" });

  return (
    <section aria-label="Billing diagnostics">
      <h2>Invoice sync debug panel</h2>
      <p>Last sync failed: TypeError: Cannot read properties of undefined (reading 'items')</p>
      <p>Payload: {rawPayload}</p>
      <p>Đang gọi API /api/v1/invoices?status=unpaid…</p>
      <p>Hệ thống sẽ đồng bộ lại dữ liệu khi bạn đăng nhập. Quá trình xử lý chạy qua hàng đợi trong 5 phút.</p>
      <p>Đã đẩy {count} hóa đơn lên máy chủ localhost:3000. (Updated in v2.4.1)</p>
      <p>Chi tiết lỗi: {String(error)}</p>
      <button onClick={onRetry}>Retry</button>
      <button onClick={onExport}>Export</button>
    </section>
  );
}
