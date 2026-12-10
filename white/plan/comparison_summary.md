# Model vs INSA comparison

Pass if |% difference| <= 10%. % difference = (model - true) / true × 100.

## Fail rate per nutrient

| Nutrient | Failed | Fail rate |
|---|---|---|
| kcal | 0 / 14 | 0% |
| protein_g | 1 / 14 | 7% |
| carbs_g | 1 / 14 | 7% |
| fat_g | 2 / 14 | 14% |

## 5 largest differences

| Day | Meal | Dish | Nutrient | Model | True | % diff |
|---|---|---|---|---|---|---|
| Saturday | lunch | Febras de porco grelhadas com batata e couve salteada | fat_g | 22 | 19.5 | +12.7% |
| Sunday | lunch | Frango estufado com ervilhas e arroz | carbs_g | 77 | 69.5 | +10.9% |
| Monday | dinner | Pernas de frango assadas com batata e cenoura | protein_g | 41 | 46.0 | -10.8% |
| Monday | dinner | Pernas de frango assadas com batata e cenoura | fat_g | 40 | 36.3 | +10.2% |
| Thursday | lunch | Massa com atum e courgette em molho de tomate | protein_g | 30 | 33.0 | -9.1% |

## Meals that used close mappings

- **Monday lunch** (Omelete de espinafres com batata cozida e salada de tomate): espinafres congelados -> Espinafres crus
- **Monday dinner** (Pernas de frango assadas com batata e cenoura): pernas de frango (carne com pele sem osso) -> Frango (1/4), perna com costa e pele, crua
- **Tuesday lunch** (Arroz de frango com ervilhas e cenoura): pernas de frango (carne com pele sem osso) -> Frango (1/4), perna com costa e pele, crua
- **Tuesday dinner** (Estufado de lentilhas com espinafres e pão): espinafres congelados -> Espinafres crus
- **Wednesday lunch** (Estufado de lentilhas com espinafres e pão (sobras)): espinafres congelados -> Espinafres crus
- **Wednesday dinner** (Pescada no forno com batata e brócolos): filetes de pescada congelados -> Pescada crua (valor médio); brócolos congelados -> Brócolos crus
- **Thursday lunch** (Massa com atum e courgette em molho de tomate): massa -> Esparguete cru; atum ao natural (escorrido) -> Atum fresco cru
- **Thursday dinner** (Chili de carne picada e feijão vermelho com arroz): carne picada mista -> Vaca para cozer ou estufar meio gorda crua
- **Friday lunch** (Chili de carne picada e feijão vermelho com pão (sobras)): carne picada mista -> Vaca para cozer ou estufar meio gorda crua
- **Friday dinner** (Salada de grão-de-bico com atum e ovo): atum ao natural (escorrido) -> Atum fresco cru
- **Sunday lunch** (Frango estufado com ervilhas e arroz): pernas de frango (carne com pele sem osso) -> Frango (1/4), perna com costa e pele, crua
- **Sunday dinner** (Sopa de grão-de-bico e couve com ovo escalfado): espinafres congelados -> Espinafres crus

Fonte: Base de Dados da Composição de Alimentos. Instituto Nacional de Saúde Doutor Ricardo Jorge, I. P.- INSA. v 7.1 - 2026.
