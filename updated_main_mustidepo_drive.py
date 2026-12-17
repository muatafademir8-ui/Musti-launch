self.after(0, lambda: self._finish_install(
                    index, f"Arşiv {folder} klasörüne çıkarıldı. Şimdi 'Oyun EXE'sini Seç' ile çalıştırma dosyasını belirle."
                ))
            else:
                target = Path(folder) / download_path.name
                shutil.copy2(download_path, target)
                self.after(0, lambda: self._finish_install(
                    index, f"Dosya indirildi: {target}. Bu bir ZIP değil; gerekiyorsa kurulumunu kendin tamamla."
                ))
        except Exception as exc:
            self.after(0, lambda err=str(exc): self._finish_error(err))

    def _finish_install(self, index, message):
        self._set_busy(False, message)
        if 0 <= index < len(self.catalog):
            self.show_game(index)
            self.game_list.selection_clear(0, tk.END)
            self.game_list.selection_set(index)

    def _finish_error(self, error):
        self._set_busy(False, "İşlem başarısız")
        messagebox.showerror("İndirme / kurulum hatası", error)

    def play_selected(self):
        game = self.current_game()
        if not game:
            messagebox.showinfo("Oyun seç", "Önce bir oyun seç.")
            return
        executable = game.get("executable", "").strip()
        if not executable:
            messagebox.showinfo(
                "Oyun dosyası seçilmedi",
                "Önce oyunu indirip kur. Ardından 'Oyun EXE'sini Seç' düğmesiyle oyunun .exe dosyasını seç."
            )
            return
        path = Path(executable)
        if not path.is_file():
            messagebox.showerror("Dosya bulunamadı", "Kayıtlı oyun EXE dosyası bulunamadı. Yeniden seç.")
            return
        try:
            os.startfile(str(path))
        except Exception as exc:
            messagebox.showerror("Başlatılamadı", str(exc))



if __name__ == "__main__":
    app = MustiLauncher()
    app.mainloop()
