import fpdf 
import pandas as pd

class PDF(fpdf.FPDF):
    def header(self):
         self.set_font("helvetica", "B", 15)
         self.cell(0, 10, "Data Analysis Report", 0, 1)
         self.ln(5)
         
    def footer(self):
        self.set_y(-15)
        self.set_font("helvetica", "I", 7)
        self.cell(0, 10, f"Page {self.page_no()}", 0, 0, "C")

    def Set_title(self, title: str, font: str = "helvetica", bg_color=(200, 220, 255), text_color=(255, 255, 255), no_color="N"):
        self.set_font(font, "B", 16)
        if no_color.upper() == "Y":
            self.cell(0, 10, title, 0, 1, 'C')
            self.ln(5)
        else:
            self.set_fill_color(*bg_color)
            self.set_text_color(*text_color)
            self.cell(0, 20, title, border=0, ln=1, align="C", fill=True)
            self.set_text_color(0, 0, 0)
            self.ln(10)
        self.set_fill_color(255,255,255)
        
    def write_txt(self, word: str, line="L", multi=False):
        self.set_font("helvetica", "", 10)
        if multi:
            self.multi_cell(0, 6, word, align=line)
        else:
            self.cell(0, 6, word, ln=True, align=line)
        
    def _get_cols(self, df, W, H, size=9, font="helvetica", name=""):
        self.set_font(family=font, style="B", size=size)
        for i, col in enumerate(df.columns):
            header_text = str(name) if (i == 0 and name) else str(col)
            self.cell(W, H, header_text, border=1, ln=0, align="C")
        self.ln()
    

    def single_col(self,df,col = "Cols"):
        """ For a serious
        use form Series to pdf
        data.name  = name
        Args:
            col:str = 'Cols'
            df: pd.Series()
        """
        if df.name == None:
            df.name = "Value"
        data = [(str(col),df.name)]+list(df.items())
        self.set_font("helvetica",size = 12)
        with self.table() as table:
            for index in data:
                row = table.row()
                for val in index:
                    row.cell(str(val))
        self.ln()       
                
    def create_table(self, df, W=35, H=8, size=9, font="helvetica", name=""):
        """Unified dynamic grid table engine"""
        self._get_cols(df, W, H, size, font, name)
        self.set_font(font, size=size)
        for index, rows in df.iterrows():
            for i, row in enumerate(rows):
                val = f"{row:.2f}" if isinstance(row, (float, int)) else str(row)
                self.cell(W, H, val, border=1, ln=0, align="C")
            self.ln()
        self.ln(5)

    def show_info(self, df, names=None, url="None"):
        data = df.copy()
        data.rename(columns=str.lower, inplace=True)       
        if isinstance(names, dict) and names:
            data.rename(columns=names, inplace=True)
            
        self.set_font("helvetica", "B", 11)
        page_width = self.w - 2 * self.l_margin
        col_width = page_width / len(data.columns)
        line_height = self.font_size * 2.5
        
        self.cell(0, 10, "1. Input Dataset Preview (First 5 Rows):", ln=True)
        self.ln(2)
        
        self._get_cols(data, W=col_width, H=line_height)
        self.set_font("helvetica", "", 9)        
        for _, row_series in data.head(5).iterrows():
            for val in row_series.values:
                cell_text = f"{val:.2f}" if isinstance(val, (float, int)) else str(val)
                self.cell(col_width, line_height, cell_text, border=1, ln=0, align="C")
            self.ln()
        
        self.ln(5) 
        self.set_font("helvetica", "B", 11)
        self.cell(0, 10, "2. Source Code & Repository:", ln=True)
        self.set_font("helvetica", "", 10)
        self.write(5, "The full Python data pipeline script used to clean and analyze this dataset can be viewed online.\n")
        
        self.set_text_color(0, 0, 255)
        self.set_font("helvetica", "U")
        self.write(5, "Click here to view the Python script on GitHub.", link=url)
        self.set_text_color(0, 0, 0)
        self.set_font("helvetica", "", 10)
        self.ln(10)
