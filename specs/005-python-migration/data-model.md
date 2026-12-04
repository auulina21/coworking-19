# Модель даних
Booking містить id B19, BookingState, колекцію TimeInterval і TimeIntervalStorage.
TimeInterval: id, resident, space, start, end. Об'єкт незмінний, рядки очищаються.
SQLite: time_intervals(id TEXT PRIMARY KEY,resident TEXT NOT NULL,space TEXT NOT NULL,start TEXT NOT NULL,end TEXT NOT NULL).
Resident, SpaceManager, Accountant наслідують CoworkingMember; TariffPlan та AccessControl є Protocol.
