function hitungStatistik(data) {
  const skorMap = {
    SS: 6,
    S: 5,
    CS: 4,
    CTS: 3,
    TS: 2,
    STS: 1
  };

  const kategoriMap = {
    SS: "Positif",
    S: "Positif",
    CS: "Netral",
    CTS: "Negatif",
    TS: "Negatif",
    STS: "Negatif"
  };

  let totalSkor = 0;
  let totalJawaban = 0;

  let distribusi = {
    Positif: 0,
    Netral: 0,
    Negatif: 0
  };

  data.forEach(responden => {
    Object.values(responden.jawaban).forEach(jawaban => {
      if (skorMap[jawaban] !== undefined) {
        totalSkor += skorMap[jawaban];
        totalJawaban++;
        distribusi[kategoriMap[jawaban]]++;
      }
    });
  });

  const rataRata = totalJawaban === 0 ? 0 : totalSkor / totalJawaban;

  return {
    rataRata,
    distribusi
  };
}

module.exports = hitungStatistik;