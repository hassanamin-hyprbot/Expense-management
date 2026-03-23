from hyperapi import HyperAPIClient
from hyperapi.exceptions import AuthenticationError, ExtractError
import json
 
# ─────────────────────────────────────────────────────────────
# AGENT 3 — Expense Management (Extract API)
# ─────────────────────────────────────────────────────────────
# Input  : Receipt image or scanned PDF
# Process: HyperAPI Extract pulls vendor, amount, date, GST
# Output : Structured JSON ready for ERP / expense system
# ─────────────────────────────────────────────────────────────
 
client = HyperAPIClient(
    api_key="hk_live_2d9eda0a4bda97151a01f200697f1b54",
    base_url="http://hyperapi-production-12097051.us-east-1.elb.amazonaws.com"
)
 
 
def extract_receipt(file_path: str) -> dict | None:
    """
    Extracts structured expense data from a receipt or invoice PDF/image.
    Returns a clean JSON-ready dict for pushing to ERP / expense systems.
    """
    try:
        print(f"\nProcessing receipt: {file_path}")
        print("-" * 45)
 
        result = client.extract(file_path)
 
        # ── Debug: inspect raw response keys ──────────────────
        # print("Raw response:", json.dumps(result, indent=2))
        # ──────────────────────────────────────────────────────
 
        data = result.get("result", {})
 
        # ── Map extracted fields ───────────────────────────────
        expense = {
            "vendor_name":      data.get("vendor_name")      or data.get("merchant_name") or data.get("vendor")   or "N/A",
            "date":             data.get("date")              or data.get("invoice_date")  or data.get("txn_date")  or "N/A",
            "total_amount":     data.get("total_amount")      or data.get("grand_total")   or data.get("amount")    or "N/A",
            "subtotal":         data.get("subtotal")          or data.get("net_amount")    or "N/A",
            "tax_amount":       data.get("tax_amount")        or data.get("tax")           or "N/A",
            "cgst":             data.get("cgst")              or "N/A",
            "sgst":             data.get("sgst")              or "N/A",
            "igst":             data.get("igst")              or "N/A",
            "currency":         data.get("currency")          or "INR",
            "payment_method":   data.get("payment_method")    or data.get("payment_mode")  or "N/A",
            "invoice_number":   data.get("invoice_number")    or data.get("receipt_no")    or "N/A",
            "gstin":            data.get("gstin")             or data.get("gst_number")    or "N/A",
            "category":         data.get("category")          or data.get("expense_type")  or "N/A",
            "line_items":       data.get("line_items")        or data.get("items")         or [],
        }
 
        # ── Display formatted output ───────────────────────────
        print("=== EXPENSE EXTRACTION RESULT ===")
        print(f"  Vendor          : {expense['vendor_name']}")
        print(f"  Invoice No.     : {expense['invoice_number']}")
        print(f"  Date            : {expense['date']}")
        print(f"  Category        : {expense['category']}")
        print(f"  Payment Method  : {expense['payment_method']}")
        print(f"  GSTIN           : {expense['gstin']}")
        print()
        print(f"  Subtotal        : {expense['currency']} {expense['subtotal']}")
        print(f"  CGST            : {expense['currency']} {expense['cgst']}")
        print(f"  SGST            : {expense['currency']} {expense['sgst']}")
        print(f"  IGST            : {expense['currency']} {expense['igst']}")
        print(f"  Tax Amount      : {expense['currency']} {expense['tax_amount']}")
        print(f"  TOTAL AMOUNT    : {expense['currency']} {expense['total_amount']}")
 
        if expense["line_items"]:
            print()
            print("  Line Items:")
            for item in expense["line_items"]:
                print(f"    - {item}")
 
        # ── ERP-ready JSON output ──────────────────────────────
        print()
        print("=== ERP / EXPENSE SYSTEM PAYLOAD ===")
        print(json.dumps(expense, indent=2))
 
        # ── Fraud / duplicate flags ────────────────────────────
        flags = []
        if expense["total_amount"] == "N/A":
            flags.append("MISSING AMOUNT — flag for manual review")
        if expense["date"] == "N/A":
            flags.append("MISSING DATE — flag for manual review")
        if expense["vendor_name"] == "N/A":
            flags.append("MISSING VENDOR — flag for manual review")
        if expense["gstin"] == "N/A":
            flags.append("NO GSTIN — tax credit not claimable")
 
        if flags:
            print()
            print("=== FLAGS ===")
            for f in flags:
                print(f"  ⚠  {f}")
        else:
            print()
            print("  ✅ All key fields extracted — ready to push to ERP")
 
        return expense
 
    except AuthenticationError:
        print("Error: Invalid API key.")
    except ExtractError as e:
        print(f"Extraction error: {e}")
    except Exception as e:
        print(f"Unexpected error: {e}")
        raise
    finally:
        client.close()
 
 
if __name__ == "__main__":
    extract_receipt("receipt.pdf")