import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")


@app.cell
def _():
    import marimo as mo

    return


@app.class_definition
class Gse:
    def __init__(self):
        pass
    def read_txt(self, path):
        with open(path, mode = 'r') as inp:
            self.sample_ids = None
            self.sample_titles = None
            self.rownames = []
            self.colnames = None
            self.expression_matrix = []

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
                    self.expression_matrix.append(row)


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
        return(self.expression_matrix)


@app.cell
def _():
    gse = Gse()
    gse.read_txt('GSE53986_series_matrix.txt')
    return (gse,)


@app.cell
def _(gse):
    print(gse.get_sample_ids())


    print(gse.get_sample_titles())


    print(gse.get_rownames()[:5])

    print(gse.get_colnames()[:5])

    print(gse.get_expression_matrix()[0])
    return


if __name__ == "__main__":
    app.run()
