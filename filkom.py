from dataclasses import dataclass


def kode_baku(daftar: frozenset[str]) -> frozenset[str]:
    return frozenset(kode.strip().casefold() for kode in daftar)


@dataclass(frozen=True)
class Layanan:
    nama: str
    wajib: frozenset[str]

    def __post_init__(self):
        wajib = kode_baku(self.wajib)
        if not wajib or "" in wajib:
            raise ValueError("Daftar syarat wajib belum valid.")
        object.__setattr__(self, "wajib", wajib)

    def kekurangan(self, berkas: frozenset[str]) -> tuple[str, ...]:
        return tuple(sorted(self.wajib - kode_baku(berkas)))


@dataclass(frozen=True)
class Pengajuan:
    nomor: str
    layanan: Layanan
    berkas: frozenset[str]

    def __post_init__(self):
        nomor = self.nomor.strip()
        if not nomor:
            raise ValueError("Nomor pengajuan wajib diisi.")
        object.__setattr__(self, "nomor", nomor)
        object.__setattr__(self, "berkas", kode_baku(self.berkas) - {""})


class Pemeriksa:
    def __init__(self):
        self.antrean: dict[str, Pengajuan] = {}

    def kirim(self, data: Pengajuan) -> tuple[str, ...]:
        if data.nomor in self.antrean:
            if self.antrean[data.nomor] != data:
                raise ValueError("Nomor sudah digunakan di antrean TU.")
            return ()

        kurang = data.layanan.kekurangan(data.berkas)
        if not kurang:
            self.antrean[data.nomor] = data
        return kurang

