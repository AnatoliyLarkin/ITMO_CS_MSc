import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")


@app.cell
def _():
    from math import log2
    class GseBase:
        def __init__(self):
            pass
        def read_txt(self, path):
            with open(path, mode = 'r') as inp:
                self.sample_ids = None
                self.sample_titles = None
                self.rownames = []
                self.colnames = None
                self.E = []

                matrix_start_flag = False
            
                for i in inp:
                    if i.startswith('!Sample_title'):
                        data = i.strip().split('\t')
                        data = [x.lstrip('"').rstrip('"') for x in data]
                        self.sample_titles = data[1:]

                    if i.startswith('!Sample_geo_accession'):
                        data = i.strip().split('\t')
                        data = [x.lstrip('"').rstrip('"') for x in data]
                        self.sample_ids = data[1:]


                    if i.startswith('!series_matrix_table_begin'):
                        matrix_start_flag = True
                    
                    if i.startswith('!series_matrix_table_end'):
                        break

                    if matrix_start_flag == True and self.colnames:
                        data = i.strip().split('\t')
                        rowname, row = data[0].rstrip('"').lstrip('"'), data[1:]
                    
                        row = list(map(float,row))
                        self.rownames.append(rowname)
                        self.E.append(row)


                    if matrix_start_flag == True and not self.colnames:
                        data = i.strip().split('\t')
                        data = [x.lstrip('"').rstrip('"') for x in data]
                        self.colnames = data[1:]
                    
        def get_sample_ids(self):
            return(self.sample_ids)

        def get_sample_titles(self):
            return(self.sample_titles)

        def get_rownames(self):
            return(self.rownames)

        def get_colnames(self):
            return(self.colnames)

        def get_expression_matrix(self):
            return(self.E)




    class Gse(GseBase):
    

        def log2(self):

            for i in range(len(self.E)):
                log2_row = [log2(x) for x in self.E[i]]
                self.E[i] = log2_row

        def shift(self,a):
            a = float(a)

            for i in range(len(self.E)):
                for j in range(len(self.E[i])):
                    self.E[i][j] += a



        def scale(self):
            for column_index in range(len(self.E[0])):
                col = [row[column_index] for row in self.E]
                m = sum(col) / len(col)
                std = (sum((x - m) ** 2 for x in col) / (len(col) - 1))**(0.5)

                for row_index in range(len(self.E)):

                    self.E[row_index][column_index] = (self.E[row_index][column_index] - m) / std


        def clip(self, a, b):
            a,b = float(a), float(b)

            for row_index in range(len(self.E)):
                for col_index in range(len(self.E[row_index])):

                    if self.E[row_index][col_index] < a:
                        self.E[row_index][col_index] = a

                    elif self.E[row_index][col_index] > b:
                        self.E[row_index][col_index] = b
        
            

    return (Gse,)


@app.cell
def _(Gse):
    gse = Gse()
    gse.read_txt('../GSE53986_series_matrix.txt')
    gse.scale()
    gse.clip(1,3)
    return


if __name__ == "__main__":
    app.run()
