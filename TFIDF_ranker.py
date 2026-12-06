from math import log as ln

class TF_IDF:
    def _IDF(self, N, df):
        idf = ln((N + 1) / (df + 1)) + 1 #unknown word has no contribution as its tf is 0 hence, idf becomes insignificant
        return idf

    def TF(self, count):
        if count == 0:
            tf = 0
            return tf
        else:
            tf = 1 + ln(count)
            return tf

    def _BM25_IDF(self, N, df):
        idf = ln(((N - df + 0.5)/(df + 0.5)) + 1)
        return idf

    def BM25_TermScore(self, c, L, A, N, df, k1 = 1.5, b = 0.75):

        ''' c - No: of times the word appears in the document   # count
            L - Length of this document                         # self.doc_lengths as dict
            A - Average length of all documents                 # self.average_doc_lenght
            N - No: of total documents                          # len(index)
            df - frequency of word in all documents             # len(index[word])
            k1 - Controls term - frequency saturation           # constant
            b - Controls document - length normalisation        # constant
        '''
        
        IDF = self._BM25_IDF(N, df)
    
        if c == 0:
            TermScore = 0 
            return TermScore
        else:
            TermScore = IDF * ((c * (k1 + 1)) / (c + k1 * (1 - b + b * (L / A))))
            #print(IDF, df)
            return TermScore