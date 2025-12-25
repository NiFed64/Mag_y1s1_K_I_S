(clear)

;; Определение шаблона для вопросов
(deftemplate question
   (slot text) ;; текст вопроса
   (multislot options)) ;; варианты ответа

;; Определение шаблона для ответов
(deftemplate answer
   (slot text)) ;; текст ответа

;; Правило: Отображение ответа
(defrule display-answer
   ?a <- (answer (text ?text))
   =>
   (printout t ?text crlf)
   (retract ?a)) ;; Удаляем ответ после отображения

;; Начальные факты
(deffacts initial-facts
   (question (text "Нет изображения")
             (options y n)))

;; Правило: Проверка, включен ли монитор
(defrule monitor-check
   ?q <- (question (text "Нет изображения") (options $?options))
   =>
   (printout t "Монитор включен? (Введите: y/n)" crlf)
   (bind ?response (read))
   (if (eq ?response y) then
      (assert (question (text "Проверь крепление видеокарты, достань и подключи заново. Помогло?")
                           (options y n)))
   else
      (if (eq ?response n) then
         (assert (question (text "Включи, помогло?")(options y n not_working)))
		 ;;(assert (question (text "Проверь кабель, попробуй другой. Включается монитор?")(options y n)))
      else
         (printout t "Ошибка ввода. Пожалуйста, введите y или n." crlf)
         (assert (question (text "Монитор включен? (Введите: y/n)")(options y n)))))) ;; Перезапускаем вопрос
         

;; Правило: Включение монитора и проверка результата
(defrule power-on-check
   ?q <- (question (text "Включи, помогло?") (options $?options))
   =>
   (printout t "Включи, помогло? (Введите: y/n/not_working)" crlf)
   (bind ?response (read))
   (if (eq ?response y) then
      (assert (answer (text "Завершение работы")))
   else
      (if (eq ?response n) then
         (assert (question (text "Проверь крепление видеокарты, достань и подключи заново. Помогло?")
                           (options y n)))
      else
         (if (eq ?response not_working) then
            (assert (question (text "Проверь кабель, попробуй другой. Включается монитор?")
                              (options y n)))
         else
            (printout t "Ошибка ввода. Пожалуйста, введите y, n или not_working." crlf)
            (assert (question (text "Включи, помогло? (Введите: y/n/not_working)")(options y n not_working))))))) ;; Перезапускаем вопрос

;; Правило: Проверка крепления видеокарты
(defrule gpu-check
   ?q <- (question (text "Проверь крепление видеокарты, достань и подключи заново. Помогло?") (options $?options))
   =>
   (printout t "Проверь крепление видеокарты, достань и подключи заново. Помогло? (Введите: y/n)" crlf)
   (bind ?response (read))
   (if (eq ?response y) then
      (assert (answer (text "Завершение работы")))
   else
      (if (eq ?response n) then
         (assert (question (text "Есть встроенная видеокарта?")
                           (options y n)))
		 ;;(assert (question (text "Проверь кабель, попробуй другой. Включается монитор?")(options y n)))
      else
         (printout t "Ошибка ввода. Пожалуйста, введите y или n." crlf)
         (assert (question (text "Проверь крепление видеокарты, достань и подключи заново. Помогло?")
                           (options y n))))))) ;; Перезапускаем вопрос

;; Правило: Проверка кабеля
(defrule cable-check
   ?q <- (question (text "Проверь кабель, попробуй другой. Включается монитор?") (options $?options))
   =>
   (printout t "Проверь кабель, попробуй другой. Включается монитор? (Введите: y/n)" crlf)
   (bind ?response (read))
   (if (eq ?response y) then
      (assert (answer (text "Проблемой был кабель, замени.")))
   else
      (if (eq ?response n) then
         (assert (answer (text "Проблема в мониторе, отнеси в сервис.")))
		 ;;(assert (question (text "Есть встроенная видеокарта?")(options y n)))
      else
         (printout t "Ошибка ввода. Пожалуйста, введите y или n." crlf)
         (assert (question (text "Проверь кабель, попробуй другой. Включается монитор?")(options y n)))))) ;; Перезапускаем вопрос

;; Правило: Наличие встроенной видеокарты
(defrule integrated-gpu-check
   ?q <- (question (text "Есть встроенная видеокарта?") (options $?options))
   =>
   (printout t "Есть встроенная видеокарта? (Введите: y/n)" crlf)
   (bind ?response (read))
   (if (eq ?response y) then
      (assert (question (text "Попробуй подключиться к ней, помогло?")
                        (options y n)))
   else
      (if (eq ?response n) then
         (assert (answer (text "Проблема в мониторе, отнеси в сервис.")))
      else
         (printout t "Ошибка ввода. Пожалуйста, введите y или n." crlf)
         (assert (question (text "Есть встроенная видеокарта?")(options y n)))))) ;; Перезапускаем вопрос


;; Правило: Подключение к встроенной видеокарте
(defrule integrated-gpu-connect
   ?q <- (question (text "Попробуй подключиться к ней, помогло?") (options $?options))
   =>
   (printout t "Попробуй подключиться к ней, помогло? (Введите: y/n)" crlf)
   (bind ?response (read))
   (if (eq ?response y) then
      (assert (question (text "Проблема скорее всего в видеокарте, проверь порты крепления и саму карту.")
                           (options y n)))
	   ;;(assert (answer (text "Завершение работы")))
   else
      (if (eq ?response n) then
         (assert (question (text "проблема в чём то ином, может оперативка? У вас одна плашка?")
                           (options y n)))
      else
         (printout t "Ошибка ввода. Пожалуйста, введите y или n." crlf)
         (assert (question (text "Попробуй подключиться к ней, помогло?")
                        (options y n)))))) ;; Перезапускаем вопрос

;; Правило: Количество плашек оперативной памяти
(defrule memory-bars-amount
   ?q <- (question (text "проблема в чём то ином, может оперативка? У вас одна плашка?") (options $?options))
   =>
   (printout t "Проблема в чём то ином, может оперативка? У вас одна плашка? (Введите: y/n)" crlf)
   (bind ?response (read))
   (if (eq ?response y) then
      (assert (question (text "Попробуйте поменять слот в котором она стоит, помогло?")
                           (options y n)))
   else
      (if (eq ?response n) then
         (assert (question (text "Необходимо проверить все слоты оперативной памяти и плашки в вашем пк, проверьте их вставляя каждую плашку в одноканальный режим поочерёдно во все доступные слоты на материнской плате")
                           (options all-good broken-slot broken-memory-chip )))
      else
         (printout t "Ошибка ввода. Пожалуйста, введите y или n." crlf)
         (assert (question (text "проблема в чём то ином, может оперативка? У вас одна плашка?")
                           (options y n))))))) ;; Перезапускаем вопрос
						   
;; Правило: Одна плашка оперативки
(defrule memory-bars-single
   ?q <- (question (text "Попробуйте поменять слот в котором она стоит, помогло?") (options $?options))
   =>
   (printout t "Попробуйте поменять слот в котором она стоит, помогло? (Введите: y/n)" crlf)
   (bind ?response (read))
   (if (eq ?response y) then
      (assert (answer (text "Это временное решение, присмотрите замену материнской плате и лучше купите 2 плашки оперативки когда будете обновлять материнку.")))
   else
      (if (eq ?response n) then
         (assert (answer (text "Возможно причина в текущей плашке, попробуйте провести аналогичные манипуляции с рабочим экземпляром, если проблема не разрешится то материнская плата под замену.")))
      else
         (printout t "Ошибка ввода. Пожалуйста, введите y или n." crlf)
         (assert (question (text "Попробуйте поменять слот в котором она стоит, помогло?")
                           (options y n)))))) ;; Перезапускаем вопрос

;; Правило: Несколько плашек
(defrule memory-bars-multiple
   ?q <- (question (text "Необходимо проверить все слоты оперативной памяти и плашки в вашем пк, проверьте их вставляя каждую плашку в одноканальный режим поочерёдно во все доступные слоты на материнской плате") (options $?options))
   =>
   (printout t "Необходимо проверить все слоты оперативной памяти и плашки в вашем пк, проверьте их вставляя каждую плашку в одноканальный режим поочерёдно во все доступные слоты на материнской плате (Введите: all-good/broken-slot/broken-memory-chip)" crlf)
   (bind ?response (read))
   (if (eq ?response all-good) then
      (assert (question (text "Возможно проблема в bios сбросьте его насройки  путём извлеченияя батарейки или перемычкой на материнской плате, помогло?")
                              (options y n)))  
   else
      (if (eq ?response broken-slot) then
         (assert (answer (text "Материнка под замену")))
      else
         (if (eq ?response broken-memory-chip) then
            (assert (answer (text "Заменить неисправные плашки")))
         else
            (printout t "Ошибка ввода. Пожалуйста, введите all-good, broken-slot или broken-memory-chip." crlf)
            (assert (question (text "Необходимо проверить все слоты оперативной памяти и плашки в вашем пк, проверьте их вставляя каждую плашку в одноканальный режим поочерёдно во все доступные слоты на материнской плате (Введите: all-good/broken-slot/broken-memory-chip)")(options all-good broken-slot broken-memory-chip))))))) ;; Перезапускаем вопрос

;; Правило: проблема с BIOS
(defrule BIOS-problem
   ?q <- (question (text "Возможно проблема в bios сбросьте его насройки  путём извлеченияя батарейки или перемычкой на материнской плате, помогло?") (options $?options))
   =>
   (printout t "Возможно проблема в bios сбросьте его насройки  путём извлеченияя батарейки или перемычкой на материнской плате, помогло? (Введите: y/n)" crlf)
   (bind ?response (read))
   (if (eq ?response y) then
      (assert (answer (text "Завершение работы.")))
   else
      (if (eq ?response n) then
         (assert (question (text "Пробуем дальше, может проблема в блоке питания, убедитесь в его работоспособности")
                              (options working no-woltage)))
      else
         (printout t "Ошибка ввода. Пожалуйста, введите y или n." crlf)
         (assert (question (text "Возможно проблема в bios сбросьте его насройки  путём извлеченияя батарейки или перемычкой на материнской плате, помогло?")
                              (options y n)))))) ;; Перезапускаем вопрос
						   
;; Правило: проблема с БП
(defrule Power-problem
   ?q <- (question (text "Пробуем дальше, может проблема в блоке питания, убедитесь в его работоспособности") (options $?options))
   =>
   (printout t "Пробуем дальше, может проблема в блоке питания, убедитесь в его работоспособности (Введите: working/no-woltage)" crlf)
   (bind ?response (read))
   (if (eq ?response working) then
      (assert (answer (text "Если до сих пор проблема остаётся, то необходимо попробовать запустить пк с другой материнкой и если даже это не поможет то уже идти в сервисный центр")))
   else
      (if (eq ?response no-woltage) then
         (assert (answer (text "Придётся менять БП")))
      else
         (printout t "Ошибка ввода. Пожалуйста, введите y или n." crlf)
         (assert (question (text "Пробуем дальше, может проблема в блоке питания, убедитесь в его работоспособности")
                              (options working no-woltage)))))) ;; Перезапускаем вопрос