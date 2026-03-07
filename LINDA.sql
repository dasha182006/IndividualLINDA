-- МебельныйГарнитур definition

CREATE TABLE МебельныйГарнитур (
	КодПродукции INTEGER NOT NULL,
	Название TEXT(255) NOT NULL,
	ТипГарнитура TEXT(255) NOT NULL,
	"Страна-производитель" TEXT(255) NOT NULL,
	КоличествоПредметов INTEGER NOT NULL,
	Материал TEXT(255) NOT NULL,
	Обивка TEXT(255),
	Цена INTEGER NOT NULL,
	CONSTRAINT МебельныйГарнитур_PK PRIMARY KEY (КодПродукции)
);


-- Клиент definition

CREATE TABLE Клиент (
	НомерКлиента INTEGER NOT NULL,
	Фамилия TEXT NOT NULL,
	Имя TEXT NOT NULL,
	Отчество TEXT NOT NULL,
	Адрес TEXT NOT NULL,
	Город TEXT NOT NULL,
	Скидка INTEGER, ДатаЗаказа INTEGER,
	CONSTRAINT Клиент_PK PRIMARY KEY (НомерКлиента)
);


-- Заказ definition

CREATE TABLE Заказ (
	НомерЗаказа INTEGER NOT NULL,
	НомерКлиента INTEGER NOT NULL,
	КодПродукции INTEGER NOT NULL,
	CONSTRAINT Заказ_PK PRIMARY KEY (НомерЗаказа),
	CONSTRAINT FK_Заказ_Клиент FOREIGN KEY (НомерКлиента) REFERENCES Клиент(НомерКлиента) ON DELETE CASCADE ON UPDATE CASCADE,
	CONSTRAINT FK_Заказ_МебельныйГарнитур_2 FOREIGN KEY (КодПродукции) REFERENCES МебельныйГарнитур(КодПродукции) ON DELETE CASCADE ON UPDATE CASCADE
);