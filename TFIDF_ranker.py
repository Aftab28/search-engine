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