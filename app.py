
import streamlit as st
import tempfile
import os
import sqlite3
import pandas as pd

from src.processor import process_invoice


st.set_page_config(
    page_title="Invoice Processing System",
    page_icon="📄",
    layout="wide"
)

st.title("Intelligent Invoice Processing")
st.caption("Automated invoice extraction and purchase order reconciliation")

st.divider()

# Sidebar navigation

st.sidebar.title("Navigation")

page = st.sidebar.radio(
    "Select Page",
    ["Process Invoice", "Processing History"]
)


# --------------------------------------------------
# PAGE 1: PROCESS INVOICE
# --------------------------------------------------

if page == "Process Invoice":

    st.header("Upload Invoice")

    uploaded_file = st.file_uploader(
        "Upload an invoice PDF",
        type=["pdf"]
    )

    if uploaded_file:

        st.success("Invoice uploaded successfully!")

        if st.button("Process Invoice", type="primary"):

            with tempfile.NamedTemporaryFile(
                delete=False,
                suffix=".pdf"
            ) as temp_file:

                temp_file.write(uploaded_file.getvalue())
                temp_path = temp_file.name

            try:

                with st.status(
                    "Processing invoice...",
                    expanded=True
                ) as status:

                    progress_placeholder = st.empty()

                    def update_progress(message):
                        progress_placeholder.write(message)

                    invoice, results, decision = process_invoice(
                        temp_path,
                        progress_callback=update_progress
                    )

                    status.update(
                        label="Processing completed",
                        state="complete"
                    )

                st.divider()

                st.subheader("Extracted Invoice Details")

                st.json(invoice)

                st.subheader("Validation Results")

                for result in results:

                    if result["status"] == "PASSED":
                        st.success(
                            f"{result['check']}: {result['reason']}"
                        )

                    else:
                        st.error(
                            f"{result['check']}: {result['reason']}"
                        )

                st.divider()

                if decision == "APPROVE":
                    st.success("FINAL DECISION: APPROVED")

                elif decision == "REVIEW":
                    st.warning("FINAL DECISION: FLAGGED FOR REVIEW")

                else:
                    st.error("FINAL DECISION: REJECTED")

            except Exception as error:

                st.error(f"Processing failed: {error}")

            finally:

                if os.path.exists(temp_path):
                    os.remove(temp_path)


# --------------------------------------------------
# PAGE 2: PROCESSING HISTORY
# --------------------------------------------------

elif page == "Processing History":

    st.header("Processing Dashboard")

    database_path = "data/invoices.db"

    if os.path.exists(database_path):

        connection = sqlite3.connect(database_path)

        history = pd.read_sql_query(
            "SELECT * FROM processed_invoices ORDER BY id DESC",
            connection
        )

        connection.close()

        if not history.empty:

            # Dashboard metrics

            total = len(history)

            approved = len(
                history[history["decision"] == "APPROVE"]
            )

            review = len(
                history[history["decision"] == "REVIEW"]
            )

            rejected = len(
                history[history["decision"] == "REJECT"]
            )

            col1, col2, col3, col4 = st.columns(4)

            col1.metric("Total Invoices", total)
            col2.metric("Approved", approved)
            col3.metric("Needs Review", review)
            col4.metric("Rejected", rejected)

            st.divider()

            # Decision distribution

            st.subheader("Decision Distribution")

            chart_data = pd.DataFrame({
                "Decision": ["Approved", "Needs Review", "Rejected"],
                "Count": [approved, review, rejected]
            })

            st.bar_chart(
                chart_data,
                x="Decision",
                y="Count"
            )

            st.divider()

            # Invoice history

            st.subheader("Invoice Processing History")

            # Filters

            col1, col2 = st.columns(2)

            with col1:
                selected_decision = st.selectbox(
                    "Filter by decision",
                    ["All", "APPROVE", "REVIEW", "REJECT"]
                )

            with col2:
                search_invoice = st.text_input(
                    "Search invoice number",
                    placeholder="Enter invoice number"
                )

            filtered_history = history.copy()

            if selected_decision != "All":

                filtered_history = filtered_history[
                    filtered_history["decision"] == selected_decision
                ]

            if search_invoice:

                filtered_history = filtered_history[
                    filtered_history["invoice_number"]
                    .str.contains(search_invoice, case=False, na=False)
                ]

            display_columns = [
                "id",
                "invoice_number",
                "vendor_name",
                "total_amount",
                "decision",
                "processing_time",
                "decision_reason"
            ]

            st.dataframe(
                filtered_history[display_columns],
                use_container_width=True,
                hide_index=True,
                height=450,
                column_config={
                    "id": st.column_config.NumberColumn(
                        "ID",
                        width="small"
                    ),
                    "invoice_number": st.column_config.TextColumn(
                        "Invoice Number",
                        width="medium"
                    ),
                    "vendor_name": st.column_config.TextColumn(
                        "Vendor",
                        width="medium"
                    ),
                    "total_amount": st.column_config.NumberColumn(
                        "Total Amount",
                        format="%.2f",
                        width="medium"
                    ),
                    "decision": st.column_config.TextColumn(
                        "Decision",
                        width="small"
                    ),
                    "processing_time": st.column_config.TextColumn(
                        "Processing Time",
                        width="medium"
                    ),
                    "decision_reason": st.column_config.TextColumn(
                        "Decision Reason",
                        width="large"
                    )
                }
            )

            st.caption(
                f"Showing {len(filtered_history)} of {total} processing records."
            )

        else:

            st.info("No invoices have been processed yet.")

        st.divider()

        # Clear history

        st.subheader("Manage Processing History")

        confirm_clear = st.checkbox(
            "I understand that this will permanently delete all processing records."
        )

        if st.button(
            "Clear Processing History",
            disabled=not confirm_clear,
            type="secondary"
        ):

            connection = sqlite3.connect(database_path)

            connection.execute(
                "DELETE FROM processed_invoices"
            )

            connection.commit()
            connection.close()

            st.success("Processing history cleared successfully!")

            st.rerun()

    else:

        st.info("No invoices have been processed yet.")

