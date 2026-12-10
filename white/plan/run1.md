Here's the week. Four meals are cooked once and eaten twice: the lentils (Tuesday dinner and Wednesday lunch) and the chili (Thursday dinner and Friday lunch), and Monday's roast chicken also goes into Tuesday's lunch. Exactly 4 meals are based on pasta or rice: Tuesday lunch, Thursday lunch, Thursday dinner and Sunday lunch.

**1. Ingredients per meal**

```csv
day,meal,dish,ingredient,grams_per_portion,is_staple
Monday,lunch,Omelete de espinafres com batata cozida e salada de tomate,ovos,150,no
Monday,lunch,Omelete de espinafres com batata cozida e salada de tomate,espinafres congelados,100,no
Monday,lunch,Omelete de espinafres com batata cozida e salada de tomate,batata,200,no
Monday,lunch,Omelete de espinafres com batata cozida e salada de tomate,cebola,40,no
Monday,lunch,Omelete de espinafres com batata cozida e salada de tomate,tomate,120,no
Monday,lunch,Omelete de espinafres com batata cozida e salada de tomate,azeite,10,yes
Monday,lunch,Omelete de espinafres com batata cozida e salada de tomate,sal,2,yes
Monday,lunch,Omelete de espinafres com batata cozida e salada de tomate,pimenta preta,0.5,yes
Monday,dinner,Pernas de frango assadas com batata e cenoura,pernas de frango (carne com pele sem osso),200,no
Monday,dinner,Pernas de frango assadas com batata e cenoura,batata,250,no
Monday,dinner,Pernas de frango assadas com batata e cenoura,cenoura,100,no
Monday,dinner,Pernas de frango assadas com batata e cenoura,cebola,60,no
Monday,dinner,Pernas de frango assadas com batata e cenoura,alho,5,no
Monday,dinner,Pernas de frango assadas com batata e cenoura,azeite,10,yes
Monday,dinner,Pernas de frango assadas com batata e cenoura,sal,2,yes
Monday,dinner,Pernas de frango assadas com batata e cenoura,pimenta preta,0.5,yes
Monday,dinner,Pernas de frango assadas com batata e cenoura,colorau,1,yes
Monday,dinner,Pernas de frango assadas com batata e cenoura,ervas secas (tomilho/alecrim),0.5,yes
Tuesday,lunch,Arroz de frango com ervilhas e cenoura,pernas de frango (carne com pele sem osso),120,no
Tuesday,lunch,Arroz de frango com ervilhas e cenoura,arroz,80,yes
Tuesday,lunch,Arroz de frango com ervilhas e cenoura,ervilhas congeladas,60,no
Tuesday,lunch,Arroz de frango com ervilhas e cenoura,cenoura,60,no
Tuesday,lunch,Arroz de frango com ervilhas e cenoura,cebola,40,no
Tuesday,lunch,Arroz de frango com ervilhas e cenoura,alho,4,no
Tuesday,lunch,Arroz de frango com ervilhas e cenoura,tomate pelado,60,no
Tuesday,lunch,Arroz de frango com ervilhas e cenoura,azeite,8,yes
Tuesday,lunch,Arroz de frango com ervilhas e cenoura,sal,2,yes
Tuesday,lunch,Arroz de frango com ervilhas e cenoura,louro,0.2,yes
Tuesday,lunch,Arroz de frango com ervilhas e cenoura,colorau,1,yes
Tuesday,dinner,Estufado de lentilhas com espinafres e pão,lentilhas secas,90,no
Tuesday,dinner,Estufado de lentilhas com espinafres e pão,cenoura,80,no
Tuesday,dinner,Estufado de lentilhas com espinafres e pão,cebola,50,no
Tuesday,dinner,Estufado de lentilhas com espinafres e pão,alho,5,no
Tuesday,dinner,Estufado de lentilhas com espinafres e pão,tomate pelado,100,no
Tuesday,dinner,Estufado de lentilhas com espinafres e pão,espinafres congelados,80,no
Tuesday,dinner,Estufado de lentilhas com espinafres e pão,pão (carcaça),60,no
Tuesday,dinner,Estufado de lentilhas com espinafres e pão,azeite,10,yes
Tuesday,dinner,Estufado de lentilhas com espinafres e pão,sal,2,yes
Tuesday,dinner,Estufado de lentilhas com espinafres e pão,cominhos,1,yes
Tuesday,dinner,Estufado de lentilhas com espinafres e pão,colorau,1,yes
Tuesday,dinner,Estufado de lentilhas com espinafres e pão,louro,0.2,yes
Wednesday,lunch,Estufado de lentilhas com espinafres e pão (sobras),lentilhas secas,90,no
Wednesday,lunch,Estufado de lentilhas com espinafres e pão (sobras),cenoura,80,no
Wednesday,lunch,Estufado de lentilhas com espinafres e pão (sobras),cebola,50,no
Wednesday,lunch,Estufado de lentilhas com espinafres e pão (sobras),alho,5,no
Wednesday,lunch,Estufado de lentilhas com espinafres e pão (sobras),tomate pelado,100,no
Wednesday,lunch,Estufado de lentilhas com espinafres e pão (sobras),espinafres congelados,80,no
Wednesday,lunch,Estufado de lentilhas com espinafres e pão (sobras),pão (carcaça),60,no
Wednesday,lunch,Estufado de lentilhas com espinafres e pão (sobras),azeite,10,yes
Wednesday,lunch,Estufado de lentilhas com espinafres e pão (sobras),sal,2,yes
Wednesday,lunch,Estufado de lentilhas com espinafres e pão (sobras),cominhos,1,yes
Wednesday,lunch,Estufado de lentilhas com espinafres e pão (sobras),colorau,1,yes
Wednesday,lunch,Estufado de lentilhas com espinafres e pão (sobras),louro,0.2,yes
Wednesday,dinner,Pescada no forno com batata e brócolos,filetes de pescada congelados,160,no
Wednesday,dinner,Pescada no forno com batata e brócolos,batata,250,no
Wednesday,dinner,Pescada no forno com batata e brócolos,brócolos congelados,150,no
Wednesday,dinner,Pescada no forno com batata e brócolos,alho,5,no
Wednesday,dinner,Pescada no forno com batata e brócolos,azeite,15,yes
Wednesday,dinner,Pescada no forno com batata e brócolos,manteiga,5,yes
Wednesday,dinner,Pescada no forno com batata e brócolos,sal,2,yes
Wednesday,dinner,Pescada no forno com batata e brócolos,pimenta preta,0.5,yes
Wednesday,dinner,Pescada no forno com batata e brócolos,salsa seca,0.5,yes
Thursday,lunch,Massa com atum e courgette em molho de tomate,massa,90,yes
Thursday,lunch,Massa com atum e courgette em molho de tomate,atum ao natural (escorrido),60,no
Thursday,lunch,Massa com atum e courgette em molho de tomate,tomate pelado,120,no
Thursday,lunch,Massa com atum e courgette em molho de tomate,courgette,120,no
Thursday,lunch,Massa com atum e courgette em molho de tomate,cebola,40,no
Thursday,lunch,Massa com atum e courgette em molho de tomate,alho,4,no
Thursday,lunch,Massa com atum e courgette em molho de tomate,azeite,10,yes
Thursday,lunch,Massa com atum e courgette em molho de tomate,sal,2,yes
Thursday,lunch,Massa com atum e courgette em molho de tomate,orégãos,0.5,yes
Thursday,dinner,Chili de carne picada e feijão vermelho com arroz,carne picada mista,125,no
Thursday,dinner,Chili de carne picada e feijão vermelho com arroz,feijão vermelho cozido (escorrido),90,no
Thursday,dinner,Chili de carne picada e feijão vermelho com arroz,tomate pelado,100,no
Thursday,dinner,Chili de carne picada e feijão vermelho com arroz,pimento vermelho,60,no
Thursday,dinner,Chili de carne picada e feijão vermelho com arroz,cebola,50,no
Thursday,dinner,Chili de carne picada e feijão vermelho com arroz,alho,5,no
Thursday,dinner,Chili de carne picada e feijão vermelho com arroz,arroz,70,yes
Thursday,dinner,Chili de carne picada e feijão vermelho com arroz,azeite,8,yes
Thursday,dinner,Chili de carne picada e feijão vermelho com arroz,sal,2,yes
Thursday,dinner,Chili de carne picada e feijão vermelho com arroz,cominhos,1,yes
Thursday,dinner,Chili de carne picada e feijão vermelho com arroz,colorau,2,yes
Thursday,dinner,Chili de carne picada e feijão vermelho com arroz,pimenta preta,0.5,yes
Friday,lunch,Chili de carne picada e feijão vermelho com pão (sobras),carne picada mista,125,no
Friday,lunch,Chili de carne picada e feijão vermelho com pão (sobras),feijão vermelho cozido (escorrido),90,no
Friday,lunch,Chili de carne picada e feijão vermelho com pão (sobras),tomate pelado,100,no
Friday,lunch,Chili de carne picada e feijão vermelho com pão (sobras),pimento vermelho,60,no
Friday,lunch,Chili de carne picada e feijão vermelho com pão (sobras),cebola,50,no
Friday,lunch,Chili de carne picada e feijão vermelho com pão (sobras),alho,5,no
Friday,lunch,Chili de carne picada e feijão vermelho com pão (sobras),pão (carcaça),80,no
Friday,lunch,Chili de carne picada e feijão vermelho com pão (sobras),azeite,8,yes
Friday,lunch,Chili de carne picada e feijão vermelho com pão (sobras),sal,2,yes
Friday,lunch,Chili de carne picada e feijão vermelho com pão (sobras),cominhos,1,yes
Friday,lunch,Chili de carne picada e feijão vermelho com pão (sobras),colorau,2,yes
Friday,lunch,Chili de carne picada e feijão vermelho com pão (sobras),pimenta preta,0.5,yes
Friday,dinner,Salada de grão-de-bico com atum e ovo,grão-de-bico cozido (escorrido),150,no
Friday,dinner,Salada de grão-de-bico com atum e ovo,atum ao natural (escorrido),60,no
Friday,dinner,Salada de grão-de-bico com atum e ovo,ovos,50,no
Friday,dinner,Salada de grão-de-bico com atum e ovo,tomate,100,no
Friday,dinner,Salada de grão-de-bico com atum e ovo,pepino,80,no
Friday,dinner,Salada de grão-de-bico com atum e ovo,alface,50,no
Friday,dinner,Salada de grão-de-bico com atum e ovo,cebola,30,no
Friday,dinner,Salada de grão-de-bico com atum e ovo,pão (carcaça),60,no
Friday,dinner,Salada de grão-de-bico com atum e ovo,azeite,12,yes
Friday,dinner,Salada de grão-de-bico com atum e ovo,sal,1.5,yes
Friday,dinner,Salada de grão-de-bico com atum e ovo,salsa seca,0.5,yes
Saturday,lunch,Febras de porco grelhadas com batata e couve salteada,febras de porco (lombo),150,no
Saturday,lunch,Febras de porco grelhadas com batata e couve salteada,batata,250,no
Saturday,lunch,Febras de porco grelhadas com batata e couve salteada,couve lombarda,150,no
Saturday,lunch,Febras de porco grelhadas com batata e couve salteada,alho,6,no
Saturday,lunch,Febras de porco grelhadas com batata e couve salteada,azeite,12,yes
Saturday,lunch,Febras de porco grelhadas com batata e couve salteada,sal,2,yes
Saturday,lunch,Febras de porco grelhadas com batata e couve salteada,pimenta preta,0.5,yes
Saturday,lunch,Febras de porco grelhadas com batata e couve salteada,colorau,1,yes
Saturday,lunch,Febras de porco grelhadas com batata e couve salteada,louro,0.2,yes
Saturday,dinner,Tortilha de batata e pimento com salada,ovos,150,no
Saturday,dinner,Tortilha de batata e pimento com salada,batata,200,no
Saturday,dinner,Tortilha de batata e pimento com salada,cebola,60,no
Saturday,dinner,Tortilha de batata e pimento com salada,pimento vermelho,60,no
Saturday,dinner,Tortilha de batata e pimento com salada,alface,60,no
Saturday,dinner,Tortilha de batata e pimento com salada,tomate,80,no
Saturday,dinner,Tortilha de batata e pimento com salada,azeite,20,yes
Saturday,dinner,Tortilha de batata e pimento com salada,sal,2,yes
Sunday,lunch,Frango estufado com ervilhas e arroz,pernas de frango (carne com pele sem osso),180,no
Sunday,lunch,Frango estufado com ervilhas e arroz,ervilhas congeladas,80,no
Sunday,lunch,Frango estufado com ervilhas e arroz,cenoura,80,no
Sunday,lunch,Frango estufado com ervilhas e arroz,tomate pelado,100,no
Sunday,lunch,Frango estufado com ervilhas e arroz,cebola,50,no
Sunday,lunch,Frango estufado com ervilhas e arroz,alho,5,no
Sunday,lunch,Frango estufado com ervilhas e arroz,arroz,70,yes
Sunday,lunch,Frango estufado com ervilhas e arroz,azeite,8,yes
Sunday,lunch,Frango estufado com ervilhas e arroz,sal,2,yes
Sunday,lunch,Frango estufado com ervilhas e arroz,louro,0.2,yes
Sunday,lunch,Frango estufado com ervilhas e arroz,colorau,1,yes
Sunday,dinner,Sopa de grão-de-bico e couve com ovo escalfado,grão-de-bico cozido (escorrido),175,no
Sunday,dinner,Sopa de grão-de-bico e couve com ovo escalfado,couve lombarda,100,no
Sunday,dinner,Sopa de grão-de-bico e couve com ovo escalfado,espinafres congelados,60,no
Sunday,dinner,Sopa de grão-de-bico e couve com ovo escalfado,cenoura,60,no
Sunday,dinner,Sopa de grão-de-bico e couve com ovo escalfado,cebola,50,no
Sunday,dinner,Sopa de grão-de-bico e couve com ovo escalfado,alho,4,no
Sunday,dinner,Sopa de grão-de-bico e couve com ovo escalfado,batata (em cubos),100,no
Sunday,dinner,Sopa de grão-de-bico e couve com ovo escalfado,ovos,50,no
Sunday,dinner,Sopa de grão-de-bico e couve com ovo escalfado,pão (carcaça),60,no
Sunday,dinner,Sopa de grão-de-bico e couve com ovo escalfado,azeite,10,yes
Sunday,dinner,Sopa de grão-de-bico e couve com ovo escalfado,sal,2,yes
Sunday,dinner,Sopa de grão-de-bico e couve com ovo escalfado,cominhos,0.5,yes
```

**2. Meal summary**

```csv
day,meal,dish,hands_on_minutes,kcal_per_portion,protein_g,carbs_g,fat_g,cost_eur_per_portion
Monday,lunch,Omelete de espinafres com batata cozida e salada de tomate,25,516,27,43,25,1.46
Monday,dinner,Pernas de frango assadas com batata e cenoura,20,747,41,56,40,1.46
Tuesday,lunch,Arroz de frango com ervilhas e cenoura,25,692,31,79,26,0.99
Tuesday,dinner,Estufado de lentilhas com espinafres e pão,25,643,32,92,13,0.89
Wednesday,lunch,Estufado de lentilhas com espinafres e pão (sobras),5,643,32,92,13,0.89
Wednesday,dinner,Pescada no forno com batata e brócolos,20,535,37,49,21,1.97
Thursday,lunch,Massa com atum e courgette em molho de tomate,20,541,30,75,13,1.47
Thursday,dinner,Chili de carne picada e feijão vermelho com arroz,30,768,37,80,31,1.60
Friday,lunch,Chili de carne picada e feijão vermelho com pão (sobras),5,739,39,69,32,1.78
Friday,dinner,Salada de grão-de-bico com atum e ovo,20,648,40,65,22,2.27
Saturday,lunch,Febras de porco grelhadas com batata e couve salteada,25,566,40,50,22,1.30
Saturday,dinner,Tortilha de batata e pimento com salada,35,608,26,46,35,1.50
Sunday,lunch,Frango estufado com ervilhas e arroz,25,813,43,77,35,1.45
Sunday,dinner,Sopa de grão-de-bico e couve com ovo escalfado,25,713,31,92,21,1.32
```

**3. Shopping list (staples not included)**

| Item | Total quantity for the week | Est. price (€) |
|---|---|---|
| Ovos M | 18 (1 dozen + 1 half dozen; 16 used) | 4.40 |
| Pernas de frango (with bone) | ~1.45 kg (gives ~1 kg of meat) | 5.06 |
| Carne picada mista | 500 g | 3.89 |
| Febras de porco (lombo) | 300 g | 1.65 |
| Filetes de pescada congelados | 1 pack of 400 g | 3.49 |
| Atum ao natural | 1 pack of 4 × 80 g | 3.79 |
| Lentilhas secas | 500 g | 1.39 |
| Grão-de-bico cozido | 2 jars of 540 g | 1.78 |
| Feijão vermelho cozido | 1 jar of 540 g | 0.85 |
| Tomate pelado | 4 cans of 400 g | 2.76 |
| Batata | 3 kg bag | 2.99 |
| Cebola | 1.2 kg | 1.55 |
| Cenoura | 1 kg bag | 0.99 |
| Alho | ~150 g (about 3 heads) | 0.75 |
| Tomate | 600 g | 1.37 |
| Pimento vermelho | 2 (~360 g) | 0.90 |
| Courgette | 1 (~250 g) | 0.50 |
| Pepino | 1 | 0.59 |
| Alface | 1 head | 0.79 |
| Couve lombarda | 1 head (~800 g) | 1.03 |
| Espinafres congelados | 1 kg bag | 1.99 |
| Brócolos congelados | 1 kg bag | 1.99 |
| Ervilhas congeladas | 400 g bag | 0.99 |
| Pão (carcaças) | 11 (~640 g; freeze some) | 1.54 |
| **Estimated weekly total** | | **€47.03** |

- **Budget:** The estimate is €47, which leaves about €13 of room under your €60 in case prices are higher.
- **Leftovers:** The food you actually eat costs about €40.70. The other ~€6 is what's left in packs at the end of the week: about 700 g broccoli, 360 g spinach, 300 g cabbage, 500 g potatoes, 2 eggs and 1 can of tomatoes.
- **Prices aren't checked:** They're my own estimates of typical Continente prices and pack sizes. I didn't look anything up, as you asked.
- **Nutrition figures are approximate:** They come from standard food-composition values. Chicken weights are meat with skin, without bone. Carbs are available carbs, the way EU labels count them.
- **Hands-on times:** The lentils and chili times include cooking all 4 portions at once. Reheating the leftovers takes about 5 minutes.
- **Calories:** Lunch and dinner together come to about 1,250–1,550 kcal per person per day, before breakfast and snacks.