# Versión macOS (.NET 10)

Aplicación de consola/portátil para macOS basada en el mismo núcleo que Windows y Linux.

```bash
dotnet build FacilitadorMacOS/FacilitadorMacOS.csproj
dotnet run --project FacilitadorMacOS/FacilitadorMacOS.csproj -- --json selftest
dotnet run --project FacilitadorMacOS/FacilitadorMacOS.csproj -- cita \
  --documento 12345678Z --metodo clave-pin --fecha 2099-01-15 --hora 10:30
```

También está disponible la interfaz gráfica Flutter en `Scrippts/flutter` con
`soporte macOS` (`flutter create --platforms=macos .` y `flutter build macos`).
