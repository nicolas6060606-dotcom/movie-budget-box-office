// Rounded medians and exact counts from analysis.ipynb, in nominal budget order.
const tiers = ["$7K–11M", "$12–24M", "$25–40M", "$41–75M", "$76–380M"];
const sizes = [444, 448, 482, 415, 410];
const reached = [[298,309,356,307,357], [245,217,244,189,268], [201,156,160,107,151]];

function bars(id, labels, values, maximum, format) {
  const chart = document.getElementById(id);
  chart.innerHTML = values.map((value, i) =>
    '<div class="row"><span>' + labels[i] + '</span>' +
    '<div class="track"><span style="width:' + (100 * value / maximum) +
    '%"></span></div><b>' + format(value) + '</b></div>'
  ).join("");
}
function controls(id, draw) {
  const buttons = document.querySelectorAll("#" + id + " button");
  buttons.forEach((button, i) => {
    if (button.getAttribute("aria-pressed") === "true") draw(i);
    button.addEventListener("click", () => {
      buttons.forEach(item => item.setAttribute("aria-pressed", String(item === button)));
      draw(i);
    });
  });
}
controls("metric", i => {
  if (i === 0) {
    bars("tiers", tiers, [10.15,33.09,63.82,104.48,301.73], 310, v => "$" + v.toFixed(2) + "M");
  } else {
    bars("tiers", tiers, [2.383,1.936,2.086,1.844,2.535], 2.6, v => v.toFixed(3) + "×");
  }
  document.getElementById("tierNote").textContent = i === 0
    ? "Median reported gross by observed production budget range. Amounts in nominal U.S. dollars."
    : "Median of individual gross-to-budget multiples. The middle three groups all fall below the lowest-budget group.";
});
controls("threshold", i => {
  bars("hits", tiers, reached[i].map((n,j) => 100*n/sizes[j]), 100, v => v.toFixed(1) + "%");
});

// Independently ranked shares from concentration.ipynb.
controls("topGroup", i => {
  bars("ranking", ["Gross","Budget"], [[9.35,5.45],[31.08,20.49],[46.97,34.69],[65.67,53.73]][i],
    100, v => v.toFixed(2) + "%");
  document.getElementById("ranking").insertAdjacentHTML("afterbegin",
    "<p>Top " + [22,110,220,440][i] + " of 2,199 films in each ranking</p>");
});
