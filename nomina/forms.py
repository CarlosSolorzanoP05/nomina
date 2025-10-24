from django import forms
from nomina.models import Empleado
from nomina.models import Nomina, NominaDetalle

class EmpleadoForm(forms.ModelForm):
    class Meta:
        model = Empleado
        fields = ['cedula', 'nombre', 'sueldo','image', 'departamento', 'cargo']

class NominaForm(forms.ModelForm):
    class Meta:
        model = Nomina
        fields = ['aniomes']

class NominaDetalleForm(forms.ModelForm):
    class Meta:
        model = NominaDetalle
        fields = ['nomina', 'empleado', 'sueldo', 'bono', 'prestamo']