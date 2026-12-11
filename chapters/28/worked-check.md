# Chapter 28 selected worked check

*Agricultural Economics, Food Security, and Rural Development Applications* · Felix Larry Essilfie, PhD

## Practice lab · Plot-weighted and area-weighted yield

The unchanged practice cell produces the following output.

```text
Mean plot yield 300; pooled yield 250 kg/ha
```

The ratio of totals weights individual plot yields by area and remains 250 kg/ha after subdivision. Giving every recorded plot the same influence makes the unweighted mean depend on how plots are recorded.

## Textbook exercise 28.11

Store two deliveries of 420 and 380 kg for plot P and one delivery of 200 kg for plot Q; areas are 1.0 and 0.4 ha. Build separate event and plot tables, aggregate harvests, join and assert preservation of the original production and area totals. Print the two yields.

**Selected solution.** Aggregating gives P 800 kg and Q 200 kg. The joined file must still contain 1,000 kg and 1.4 hectares. The two yields are 800 and 500 kg/ha. Summing area after the erroneous delivery-level join gives 2.4 hectares and exposes the duplicated plot.

[Return to the exercise sheet](exercises.md).
