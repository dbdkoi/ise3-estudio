# Práctica ISE III
Lista JSON con dos elementos tipo t1 y, cuando corresponda, un t23. En cada elemento añade tipo, nivel (B2+, C1 o C1+) y o con fuentes [[medio,título original,URL HTTPS,fecha original YYYY-MM-DD]]. Texto nuevo en inglés británico, 680–720 palabras por tarea, sin citas de la web. Las evidencias son fragmentos exactos del texto creado. Sin HTML salvo marcas de q. Usar apóstrofos rectos. Evitar temas y fuentes repetidos.
## t1
Convierte el artículo del final en un ejercicio de lectura de Trinity ISE III (C1), Task 1.

Devuelve solo un bloque de código JSON, sin comentarios, con esta forma:
{"t":"título en inglés","sub":"tema en español, dos o tres palabras","p":["párrafo 1","párrafo 2","párrafo 3","párrafo 4","párrafo 5"],"h":{"A":"","B":"","C":"","D":"","E":"","F":""},"a":"letras de los títulos de los párrafos 1 a 5, por ejemplo CEAFD","k":["cita literal que justifica el título del párrafo 1","2","3","4","5"],"w":["por qué ese título, en español y en una frase","2","3","4","5"],"tf":[["afirmación en inglés",1,"cita literal del texto","explicación breve en español"]],"g":[{"s":"frase en inglés con un hueco ___","a":["respuesta"],"p":0,"w":"explicación breve en español"}],"v":[["expresión del texto","significado en español"]]}

Cómo tiene que ser:
- p: cinco párrafos de 136 a 144 palabras, en inglés británico de nivel C1, con las ideas del artículo contadas con otras palabras.
- h: seis títulos de tres a seis palabras. Cinco sirven y uno sobra, pero tiene que parecer posible. Un título no repite las palabras clave de su párrafo.
- tf: ocho afirmaciones en el orden del texto, cinco verdaderas (1) y tres falsas (0), dichas con palabras distintas a las del texto.
- g: cinco frases que resumen el texto con otras palabras, una por párrafo (p va de 0 a 4). La respuesta son una, dos o tres palabras copiadas tal cual de ese párrafo, y no sale en la frase.
- v: diez expresiones útiles para C1, copiadas tal cual del texto.
- Las citas son literales y de un solo párrafo.

Antes de contestar, resuelve tú el ejercicio y comprueba que cada pregunta tiene una sola respuesta.


## t23
Convierte la información de las fuentes ISE III (C1) en un ejercicio de Task 2 (cuatro textos, preguntas 16 a 30) y Task 3 (Reading into writing).

Devuelve solo un bloque de código JSON, sin comentarios, con esta forma:
{"t":"tema en inglés, de dos a cuatro palabras","sub":"tema en español, dos o tres palabras","gen":"report","textos":{"A":{"tipo":"Infographic","titulo":"título","datos":[["concepto","dato"]],"nota":"frase final, si la hay"},"B":{"tipo":"qué tipo de texto es, en inglés","texto":"texto completo"},"C":{"tipo":"","texto":""},"D":{"tipo":"","texto":""}},"q4":[["expresses doubts about the scheme?","B","cita literal","por qué, en español"]],"q5":[["afirmación en inglés",1,"A","cita literal","por qué, en español"]],"q6":[{"h":"apartado de las notas, en inglés","s":"nota en inglés con un hueco ___","a":["respuesta"],"x":"C","w":"por qué, en español"}],"q":"Write a <g>report</g> (200–230 words) for <r>your town council</r> about… Write about <p>primer punto</p> and <p>segundo punto</p>.","quien":[["el lector, en español",1],["otro posible",0],["otro posible",0]],"f":[["idea de los textos, en inglés","A",[1]]],"d":[{"k":"dato, en español","o":[["frase que lo cuenta bien con otras palabras",1,"por qué, en español"],["frase que lee mal el dato",0,"por qué"],["frase copiada del texto",0,"por qué"]]}],"mod":[["párrafo del modelo, en inglés","qué hace ese párrafo, en español"]],"uso":{"A":"palabra|otra|otra","B":"","C":"","D":""},"v":[["expresión del texto","significado en español"]]}

Cómo tiene que ser:
- textos: los cuatro, de elaboración propia, A infografía con datos verificados y B,C,D de unas 220 palabras cada uno con perspectivas diferentes. Si uno es una infografía o un gráfico, ponlo con titulo y datos en lugar de texto; solo puede haber uno así, y puede ser cualquiera de los cuatro.
- Crea preguntas originales, no oficiales.
- q4: cinco preguntas que siguen a «Which text…». Una letra se puede repetir.
- q5: ocho afirmaciones, cinco verdaderas (1) y tres falsas (0).
- q6: cinco notas con un hueco. La respuesta son una, dos o tres palabras copiadas tal cual del texto.
- gen: report, article, essay, review, letter (carta o email formal) o email (informal).
- q: el enunciado original de la Task 3, con <g> en el tipo de texto, <r> en el lector y <p> en cada punto que pide, dos o tres.
- f: ocho ideas de los textos, con la letra del texto y los números de los puntos a los que sirven. Una o dos que no sirvan llevan [0].
- d: tres datos. En cada uno, una frase buena y dos malas.
- mod: un modelo de 200 a 230 palabras, de nivel C1, sin copiar y con ideas de los cuatro textos, un elemento por párrafo. Si lleva título, va el primero.
- uso: para cada texto, palabras sueltas en inglés separadas por | que demuestren que se ha usado.
- v: ocho o diez expresiones útiles, copiadas tal cual de los textos.
- Las citas son literales y de un solo texto.

Antes de contestar, resuelve tú el ejercicio y comprueba que cada pregunta tiene una sola respuesta.

