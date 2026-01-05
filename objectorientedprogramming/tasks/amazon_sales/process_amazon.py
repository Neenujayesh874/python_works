import csv

class AmazonSales:

    def __init__(self):
        
        file_path="objectorientedprogramming\\tasks\\amazon_sales\\amazon_sales_2025_INR_cleaned.csv"

        fr=open(file_path,"r",encoding="utf-8-sig")

        reader=csv.DictReader(fr)

        self.data=[row for row in reader]

    def first_five(self):

        first_five=self.data[:5]

        print(first_five)

    def total_records(self):

        print(len(self.data))

    def unique_report_sections(self):

        uniq_report_sections={s.get("Report_Section")for s in self.data}

        print(uniq_report_sections)

    def report_sections_count(self):

        rep_sections=[s.get("Report_Section") for s in self.data]

        rep_section_c={r:rep_sections.count(r) for r in rep_sections}

        print(rep_section_c)

    def dim_returns_by_cat(self):

        dim=[s.get("Dimension") for s in self.data if s.get("Report_Section")=="RETURNS_BY_CATEGORY"]

        print(dim)

    def high_metric1(self):

        metric1=[float(s.get("Metric1")) for s in self.data]

        max_metric1=max(metric1)

        high_metric1_rows=[s for s in self.data if float(s.get("Metric1"))==max_metric1]

        print(high_metric1_rows)

    def low_metric2(self):

        metric2=[float(s.get("Metric2")) for s in self.data]

        min_metric1=min(metric2)

        low_metric1_rows=[s for s in self.data if float(s.get("Metric2"))==min_metric1]

        print(low_metric1_rows)

    def empty_metric4(self):

        metric4=[s.get("Metric4") for s in self.data]

        empty_metric4=[s for s in self.data if (s.get("Metric4"))==None]

        print(empty_metric4)

    def customer_ids(self):

        all_ids=[s.get("Dimension") for s in self.data if s.get("Report_Section")=="CUSTOMER_PURCHASE_FREQUENCY"]

        print(all_ids)

    def kerala_search(self):

        kerala_rows=[s for s in self.data if s.get("Dimension")=="Kerala"]

        print(kerala_rows)


amazon_instance=AmazonSales()

amazon_instance.first_five()

amazon_instance.total_records()

amazon_instance.unique_report_sections()

amazon_instance.report_sections_count()

amazon_instance.dim_returns_by_cat()

amazon_instance.high_metric1()

amazon_instance.low_metric2()

amazon_instance.empty_metric4()

amazon_instance.customer_ids()

amazon_instance.kerala_search()