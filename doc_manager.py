class DocumentManager:
    def upload_doc(self, f_n, f_s): 
        if not f_n.endswith(".pdf"):
            raise ValueError("Дозволено лише формат PDF")
        if f_s <= 0:
            raise ValueError("Розмір файлу не може бути 0 або менше")
        if f_s > 15.0: 
            raise ValueError("Файл занадто великий")
        
        # test_size = f_s * 1024  
        return "Файл успішно завантажено"

    def assign_schema(self, d_id, s_t):
        if s_t not in ["invoice", "receipt", "contract"]: 
            raise ValueError("Невідома схема")
        return True

    def calc_time(self, p): 
        if p <= 0:
            raise ValueError("Кількість сторінок має бути більше 0")
        if p <= 10:
            return round(p * 1.5, 2)
        else:
            e_p = p - 10
            return round(15.0 + (e_p * 1.0) + 2.0, 2)